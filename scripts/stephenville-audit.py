#!/usr/bin/env python3
"""Read-only audit of archived Stephenville FAA files; no object identification."""
import argparse, bisect, collections, datetime as dt, hashlib, json, math, pathlib, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
BASE="https://documents.theblackvault.com/documents/Stephenville/"
ZEN="https://zenodo.org/records/10530422/files/"
HASHES={
"FTW_08Jan2008_2200.txt":"b34120a65c579b1afcac06c46728990b",
"FTW_08Jan2008_2230.txt":"3cdd8e51b245c88152f1c580fbec5d58",
"FTW_08Jan2008_2300.txt":"808fae179ddc05ae136e1db6783427f5",
"FTW_08Jan2008_2330.txt":"c37969b38afa4a19612332ea2960a382",
"FTW_09Jan2008_0000.txt":"b84900cd647ac519f9bfc6d1cd0cbf27",
"FTW_09Jan2008_0030.txt":"2106d5b94369f9d5aebb8aa444f2dbd8",
"FTW_09Jan2008_0100.txt":"e3ba6412671fe34bf7582be4e8b93b92",
"FTW_09Jan2008_0130.txt":"815272b8fec36f6e0c0fa53816e88738",
"QAZ_09Jan2008_0000.txt":"c77ba37841831341373d2494573d93c7",
}
START=dt.datetime(2008,1,8,22,tzinfo=dt.timezone.utc)
def dms(s):
    a,b,c,h=s.split()
    v=int(a)+int(b)/60+float(c)/3600
    if h not in ("N","S","E","W") or not 0<=int(b)<60 or not 0<=float(c)<60: raise ValueError(s)
    return -v if h in ("S","W") else v
def parse(line):
    f=line.rstrip("\r\n").split("\t")
    if len(f)<4: raise ValueError("short record")
    t=dt.datetime.strptime(f[1]+" "+f[2],"%d %b %Y %H:%M:%S.%f").replace(tzinfo=dt.timezone.utc)
    row={"site":f[0],"t":(t-START).total_seconds(),"kind":f[3]}
    if len(f)>=10 and f[8].strip() and f[9].strip():
        row.update(lat=dms(f[8]),lon=dms(f[9]),code=f[7],mc=f[6],rl=int(f[10]) if len(f)>10 and f[10].strip() else None)
    return row
def miles(a,b):
    p,q=map(math.radians,(a["lat"],b["lat"]))
    h=math.sin((q-p)/2)**2+math.cos(p)*math.cos(q)*math.sin(math.radians(b["lon"]-a["lon"])/2)**2
    return 3958.7613*2*math.asin(math.sqrt(min(1,max(0,h))))
def obtain(name,folder,download):
    p=folder/name
    errors=[]
    if not p.exists() and download:
        for u in (BASE+name,ZEN+name+"?download=1"):
            try:
                with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"UAP-Atlas research data verification"}),timeout=25) as res: b=res.read(15_000_001)
                if len(b)>15_000_000 or hashlib.md5(b).hexdigest()!=HASHES[name]: raise ValueError("size or MD5 mismatch")
                p.write_bytes(b);break
            except Exception as e: errors.append(type(e).__name__+": "+str(e)[:160])
    if not p.exists(): return {"file":name,"status":"unavailable","errors":errors},[],[]
    b=p.read_bytes()
    md5=hashlib.md5(b).hexdigest()
    meta={"file":name,"bytes":len(b),"md5":md5,"sha256":hashlib.sha256(b).hexdigest(),"status":"verified" if md5==HASHES[name] else "checksum-mismatch"}
    if meta["status"]!="verified": return meta,[],[]
    kinds=collections.Counter();errors=0;weak=[];control=[]
    lines=b.decode("ascii",errors="replace").splitlines()
    if lines[0].strip().split("\t")[:4]!=["Id","Date","Time","MsgType"]: raise ValueError("unexpected header")
    for i,line in enumerate(lines[1:],2):
        try: r=parse(line)
        except (ValueError,IndexError): errors+=1;continue
        kinds[r["kind"]]+=1
        if "lat" not in r: continue
        if r["site"]=="QAZ" and r["code"]=="1462" and 7200<=r["t"]<7210: control.append(r)
        # Fixed graph 4-2 bounding box. RL=4 and Sch are candidate filters, not object identity.
        if r["site"]=="FTW" and r["kind"]=="Sch" and r["rl"]==4 and 31.9<=r["lat"]<=32.4 and -98.5<=r["lon"]<=-97.8:
            weak.append(r)
    meta.update(rows=len(lines)-1,kinds=dict(kinds),parse_errors=errors,weak_roi=len(weak))
    return meta,weak,control
def candidates(rows):
    rows=sorted(rows,key=lambda r:r["t"]); times=[r["t"] for r in rows]
    counts=collections.Counter();target=[]
    for i,a in enumerate(rows):
        lo=bisect.bisect_left(times,a["t"]+19,i+1); hi=bisect.bisect_right(times,a["t"]+21,lo)
        for b in rows[lo:hi]:
            speed=miles(a,b)*3600/(b["t"]-a["t"])
            if 1900<=speed<=2300:
                block=int(a["t"]//300)
                counts[block]+=1
                if 8100<=a["t"]<8400:
                    target.append({"a":a,"b":b,"conditional_mph":round(speed,1)})
    return {"criteria":"FTW Sch RL4; fixed graph bounds; 19–21s; 1900–2300 mph implied straight-line displacement; no track association",
            "pairs_by_5min_block":dict(sorted(counts.items())),"target_window_pairs":target[:100],"target_window_total":len(target),
            "limitations":"Outcome-informed screening box and speed window; descriptive comparison, not a statistical significance test. Pairs may share detections. Missing files invalidate complete baseline."}
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--folder",type=pathlib.Path,default=pathlib.Path("radar-cache"));ap.add_argument("--download",action="store_true");ap.add_argument("--output",type=pathlib.Path,default=pathlib.Path("stephenville-audit.json"));args=ap.parse_args()
    args.folder.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool: results=list(pool.map(lambda name:obtain(name,args.folder,args.download),HASHES))
    meta=[r[0] for r in results]; weak=[x for r in results for x in r[1]]; controls=[x for r in results for x in r[2]]
    summary={"files":meta,"verified_files":sum(x["status"]=="verified" for x in meta),"ftw_complete":all(x["status"]=="verified" for x in meta if x["file"].startswith("FTW")),"screen":candidates(weak) if all(x["status"]=="verified" and x.get("parse_errors")==0 for x in meta if x["file"].startswith("FTW")) else None,"qaz_control_sample":controls,"claim":"No independently established common object or extraordinary performance."}
    args.output.write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps({k:summary[k] for k in ("verified_files","ftw_complete","claim")},indent=2))
    print("screen target pairs:",summary["screen"]["target_window_total"] if summary["screen"] is not None else "NOT EVALUATED: incomplete or unparsed FTW files")
    if args.download and summary["screen"] is None: raise SystemExit(2)
if __name__=="__main__": main()
