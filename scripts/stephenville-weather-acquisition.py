#!/usr/bin/env python3
"""Recover archived observations for Phase 17. No contact with custodians."""
import csv, datetime as dt, hashlib, io, json, math, pathlib, re, urllib.request, urllib.parse, zipfile, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
OUT=pathlib.Path("phase17-weather"); OUT.mkdir(exist_ok=True)
UTC=dt.timezone.utc
TIMES={(2008,1,8,12),(2008,1,9,0),(2008,1,9,12)}
STATIONS={"Fort Worth":"USM00072249","Midland":"USM00072265","Del Rio":"USM00072261"}
CANDIDATES={"early pooled":(18.53,134.75),"early Rogers":(37.98,118.41),"long FTW":(43.66,120.66),"Dublin":(53.56,138.64)}
BASE="https://www.ncei.noaa.gov/pub/data/igra/data/data-por/"
BUCKETS=["https://unidata-nexrad-level2.s3.amazonaws.com/","https://noaa-nexrad-level2.s3.amazonaws.com/"]
def get(url,cap):
    req=urllib.request.Request(url,headers={"User-Agent":"UAP Atlas archival meteorology research"})
    with urllib.request.urlopen(req,timeout=45) as r:
        data=r.read(cap+1)
    if len(data)>cap:raise ValueError("response exceeds bound")
    return data
def sha(data):return hashlib.sha256(data).hexdigest()
def parse(lines):
    header=None;records=[];raw=[];selected=[];expected=0
    def finish():
        if header is not None and len(raw)-1!=expected:raise ValueError("selected sounding level count mismatch")
        if header is not None: selected.append({"header":header,"rows":records[:],"raw":raw[:]})
    for line in lines:
        line=line.rstrip("\r\n")
        if line.startswith("#"):
            finish();header=None;records=[];raw=[]
            x=line.split()
            stamp=tuple(map(int,x[1:5]))
            if stamp in TIMES:
                header=line;raw=[line];expected=int(x[6])
        elif header is not None:
            raw.append(line)
            h=int(line[16:21]);direction=int(line[40:45]);s=int(line[46:51])
            if h<-500 or direction<0 or direction>360 or s<0:continue
            pressure=int(line[9:15]);temp=int(line[22:27])
            records.append({"height_m_msl":h,"pressure_pa":pressure if pressure>0 else None,"temp_c":temp/10 if temp>-9990 else None,"wind_from_deg":direction,"wind_ms":s/10,"wind_mph":s/10*2.2369362921,"level_code":line[:2],"height_flag":line[21:22],"temp_flag":line[27:28]})
    finish();return selected
def compare(rows):
    out={}
    # Compare actual reported wind levels, no unobserved altitude interpolation.
    for name,(mph,bearing) in CANDIDATES.items():
        v=mph/2.2369362921
        a=math.radians(bearing)
        def err(r):
            ang=math.radians((r["wind_from_deg"]+180)%360)
            return math.hypot(v*math.sin(a)-r["wind_ms"]*math.sin(ang),v*math.cos(a)-r["wind_ms"]*math.cos(ang))
        valid=[r for r in rows if 0<=r["height_m_msl"]<=15000]
        matches=sorted(valid,key=err)
        out[name]={"levels_tested":len(matches),"best_observed_level":{**matches[0],"vector_residual_ms":err(matches[0])} if matches else None,"levels_within_2ms":sum(err(r)<=2 for r in matches),"levels_within_5ms":sum(err(r)<=5 for r in matches)}
    return out
def sound(item):
    name,station=item;url=BASE+station+"-data.txt.zip"
    result={"station":station,"name":name,"url":url,"status":"unavailable"}
    try:
        data=get(url,80_000_000)
        result.update(zip_sha256=sha(data),zip_bytes=len(data))
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            entries=[x for x in z.infolist() if x.filename.endswith(".txt")]
            if len(entries)!=1 or entries[0].file_size>500_000_000:raise ValueError("unexpected archive structure")
            with z.open(entries[0]) as f: records=parse(io.TextIOWrapper(f,encoding="ascii"))
        if any(x["header"][1:12]!=station for x in records):raise ValueError("station mismatch")
        result["soundings"]=[]
        for s in records:
            stem=station+"-"+''.join(s["header"].split()[1:5])
            raw=("\n".join(s["raw"])+"\n").encode()
            (OUT/(stem+".txt")).write_bytes(raw)
            result["soundings"].append({"header":s["header"],"raw_sha256":sha(raw),"rows":s["rows"],"comparison":compare(s["rows"])})
        result["status"]="complete" if len(records)==3 else "partial"
    except Exception as e:result["error"]=type(e).__name__+": "+str(e)[:300]
    return result
def inventory(site):
    res={"site":site,"status":"unavailable","attempts":[]}
    for base in BUCKETS:
        try:
            objects=[]
            for day in ("08","09"):
                prefix="2008/01/"+day+"/"+site+"/"
                url=base+"?"+urllib.parse.urlencode({"list-type":"2","prefix":prefix})
                data=get(url,3_000_000);(OUT/(site+"-"+day+"-inventory.xml")).write_bytes(data)
                root=ET.fromstring(data)
                if root.findtext("{*}IsTruncated")!="false":raise ValueError("truncated inventory")
                for c in root.findall("{*}Contents"):
                    k=c.findtext("{*}Key");m=re.search(site+r"(\d{8})_(\d{6})",k or "")
                    if not m or "MDM" in k:continue
                    t=dt.datetime.strptime(m.group(1)+m.group(2),"%Y%m%d%H%M%S").replace(tzinfo=UTC)
                    if dt.datetime(2008,1,8,22,tzinfo=UTC)<=t<dt.datetime(2008,1,9,2,tzinfo=UTC):
                        objects.append({"key":k,"utc":t.isoformat(),"bytes":int(c.findtext("{*}Size")),"etag":c.findtext("{*}ETag")})
            if not objects:raise ValueError("no volumes in requested interval")
            res.update(status="inventory recovered",bucket=base,objects=objects)
            # Two representative independent weather-radar volumes per site.
            res["samples"]=[]
            for target in ("2008-01-08T22:30:00+00:00","2008-01-09T01:23:00+00:00"):
                near=min(objects,key=lambda x:abs((dt.datetime.fromisoformat(x["utc"])-dt.datetime.fromisoformat(target)).total_seconds()))
                s={"target_utc":target,**near}
                try:
                    if not 1<=near["bytes"]<=30_000_000:raise ValueError("size outside bound")
                    b=get(base+urllib.parse.quote(near["key"],safe="/"),near["bytes"])
                    if len(b)!=near["bytes"]:raise ValueError("size mismatch")
                    etag=(near["etag"] or "").strip('"')
                    if re.fullmatch("[a-fA-F0-9]{32}",etag) and hashlib.md5(b).hexdigest()!=etag.lower():raise ValueError("single-part ETag MD5 mismatch")
                    # Inventory and bytes only; no claim of decoded meteorological features.
                    (OUT/pathlib.Path(near["key"]).name).write_bytes(b)
                    s.update(status="downloaded",sha256=sha(b),header_hex=b[:24].hex())
                except Exception as e:s.update(status="failed",error=str(e)[:300])
                res["samples"].append(s)
            return res
        except Exception as e:res["attempts"].append({"bucket":base,"error":str(e)[:300]})
    return res
with ThreadPoolExecutor(max_workers=5) as pool:
    soundings=list(pool.map(sound,STATIONS.items()))
    radars=list(pool.map(inventory,["KFWS","KDYX","KGRK"]))
summary={"soundings":soundings,"weather_radar":radars,"limitations":["Station profiles are not co-located with FAA plots, sampled at discrete launch times; altitude unknown; best match across levels is exploratory, not identity.","Measured reported height/wind levels only; no altitude interpolation.","NEXRAD inventory and sample bytes only; reflectivity/velocity not decoded, no association claimed."]}
(OUT/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
for x in soundings:
    print(x["name"],x["status"],x.get("error",""))
    for s in x.get("soundings",[]):print(s["header"],len(s["rows"]),json.dumps(s["comparison"]))
for x in radars:print(x["site"],x["status"],len(x.get("objects",[])),x.get("samples",[]),x.get("attempts",[]))
