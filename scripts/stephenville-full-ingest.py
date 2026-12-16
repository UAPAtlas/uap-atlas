#!/usr/bin/env python3
"""Verify the five-site FAA archive and export a bounded, provenance-preserving research subset.
No object association or anomaly finding is performed by this stage.
"""
import argparse, collections, csv, datetime as dt, gzip, hashlib, importlib.util, json, pathlib, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT=pathlib.Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("initial_audit",ROOT/"stephenville-audit.py")
initial=importlib.util.module_from_spec(spec)
spec.loader.exec_module(initial)
SITES=("FTW","QAZ","QOO","QYS","RSG")
START=initial.START
EXPECTED={site+"_"+(START+dt.timedelta(minutes=30*i)).strftime("%d%b%Y_%H%M")+".txt":(site,i*1800) for site in SITES for i in range(8)}
RECORD_API="https://zenodo.org/api/records/10530422"
MAX_FILE=30_000_000
REGION={"lat":[31.5,32.6],"lon":[-99.0,-97.5],"sites":["FTW","QYS"]}
PLOT_KINDS={"Sch","Reinf","Bcn"}

def read_url(url,cap):
    req=urllib.request.Request(url,headers={"User-Agent":"UAP-Atlas archival research audit","Accept":"*/*"})
    with urllib.request.urlopen(req,timeout=60) as response:
        data=response.read(cap+1)
    if len(data)>cap: raise ValueError("response exceeds size limit")
    return data

def manifest():
    doc=json.loads(read_url(RECORD_API,2_000_000))
    entries=doc["files"]
    if not isinstance(entries,list): raise ValueError("unexpected repository manifest format")
    selected={}
    for item in entries:
        name=item.get("key")
        if name not in EXPECTED: continue
        if name in selected: raise ValueError("duplicate filename in repository manifest")
        match=re.fullmatch(r"md5:([0-9a-fA-F]{32})",item.get("checksum",""))
        size=item.get("size")
        if not match or not isinstance(size,int) or not 0<size<=MAX_FILE: raise ValueError("invalid checksum or size: "+name)
        selected[name]={"md5":match.group(1).lower(),"bytes":size}
    if set(selected)!=set(EXPECTED): raise ValueError("archive manifest does not contain exactly 40 expected file names")
    for name,checksum in initial.HASHES.items():
        if selected[name]["md5"]!=checksum: raise ValueError("manifest conflicts with pinned initial-audit hash: "+name)
    return selected

def get_file(name,entry,folder):
    p=folder/name
    failures=[]
    if p.exists():
        data=p.read_bytes()
        if len(data)==entry["bytes"] and hashlib.md5(data).hexdigest()==entry["md5"]:
            return data,"local verified cache",failures
        failures.append("local cache failed size/hash verification")
    for base,suffix in ((initial.BASE,""),(initial.ZEN,"?download=1")):
        try:
            data=read_url(base+name+suffix,entry["bytes"])
            if len(data)!=entry["bytes"] or hashlib.md5(data).hexdigest()!=entry["md5"]: raise ValueError("size or MD5 mismatch")
            p.write_bytes(data)
            return data,base,failures
        except Exception as exc: failures.append(type(exc).__name__+": "+str(exc)[:150])
    return None,None,failures

def examine(name,entry,folder):
    site,begin=EXPECTED[name]
    data,source,failures=get_file(name,entry,folder)
    meta={"file":name,"site":site,"expected_utc_start":(START+dt.timedelta(seconds=begin)).isoformat(),"expected_md5":entry["md5"],"expected_bytes":entry["bytes"],"download_errors":failures}
    if data is None: return {**meta,"status":"unavailable"},[]
    meta.update(status="verified",source=source,bytes=len(data),md5=hashlib.md5(data).hexdigest(),sha256=hashlib.sha256(data).hexdigest())
    counts=collections.Counter(); issues=collections.Counter(); subset=[]; examples=[]; min_t=None;max_t=None
    lines=data.decode("ascii",errors="replace").splitlines()
    header=lines[0].strip().split("\t") if lines else []
    if header[:4]!=["Id","Date","Time","MsgType"]:
        return {**meta,"status":"unexpected-header","header":header},[]
    for line_num,line in enumerate(lines[1:],2):
        try: row=initial.parse(line)
        except (ValueError,IndexError,OverflowError) as exc:
            issues["parse_error"]+=1
            if len(examples)<5: examples.append({"line":line_num,"error":str(exc)[:120]})
            continue
        counts[row["kind"]]+=1
        t=row["t"];min_t=t if min_t is None else min(min_t,t);max_t=t if max_t is None else max(max_t,t)
        if row["site"]!=site: issues["site_mismatch"]+=1
        if not begin<=t<begin+1800: issues["outside_nominal_half_hour"]+=1
        if row["kind"] in PLOT_KINDS:
            if "lat" not in row: issues["plot_missing_coordinates"]+=1;continue
            if abs(row["lat"])>90 or abs(row["lon"])>180: issues["invalid_coordinates"]+=1;continue
            if site in REGION["sites"] and REGION["lat"][0]<=row["lat"]<=REGION["lat"][1] and REGION["lon"][0]<=row["lon"]<=REGION["lon"][1]:
                fields=line.split("\t")
                subset.append([name,line_num,site,(START+dt.timedelta(seconds=t)).isoformat(timespec="milliseconds"),row["kind"],fields[4],fields[5],row["mc"],row["code"],row["lat"],row["lon"],row["rl"]])
    meta.update(rows=len(lines)-1,parsed_rows=sum(counts.values()),kinds=dict(counts),issues=dict(issues),parse_error_examples=examples,earliest_seconds=min_t,latest_seconds=max_t,subset_rows=len(subset))
    if any(issues[k] for k in ("parse_error","site_mismatch","invalid_coordinates")): meta["status"]="verified-with-data-issues"
    return meta,subset

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--folder",type=pathlib.Path,default=pathlib.Path("radar-cache"))
    parser.add_argument("--output",type=pathlib.Path,default=pathlib.Path("stephenville-full-ingest.json"))
    parser.add_argument("--subset",type=pathlib.Path,default=pathlib.Path("stephenville-ftw-qys-region.csv.gz"))
    args=parser.parse_args();args.folder.mkdir(parents=True,exist_ok=True)
    summary={"archive":"10.5281/zenodo.10530422","expected_files":40,"status":"incomplete","region":REGION,"claim":"Acquisition and format audit only. No common-target association or performance inference."}
    try:
        entries=manifest()
        summary["manifest"]=entries
        with ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(lambda name:examine(name,entries[name],args.folder),sorted(EXPECTED)))
        summary["files"]=[meta for meta,_ in results]
        summary["verified_files"]=sum(m["status"] in ("verified","verified-with-data-issues") for m,_ in results)
        summary["fully_parsed_files"]=sum(m["status"]=="verified" for m,_ in results)
        summary["total_exported_rows"]=sum(m.get("rows",0) for m,_ in results)
        by_site={}
        for site in SITES:
            files=[m for m,_ in results if m["site"]==site]
            counts=collections.Counter()
            for m in files: counts.update(m.get("kinds",{}))
            by_site[site]={"files_verified":sum(m["status"] in ("verified","verified-with-data-issues") for m in files),"rows":sum(m.get("rows",0) for m in files),"message_types":dict(counts)}
        summary["by_site"]=by_site
        summary["subset_rows"]=sum(len(rows) for _,rows in results)
        summary["status"]="complete" if summary["fully_parsed_files"]==40 else "incomplete"
        if summary["status"]=="complete":
            with gzip.open(args.subset,"wt",encoding="utf-8",newline="") as out:
                writer=csv.writer(out);writer.writerow(["file","source_line","site","utc","kind","range_original","azimuth_original","mode_c_original","mode3_original","lat_deg","lon_deg","RL"])
                for _,rows in results: writer.writerows(rows)
            summary["subset_sha256"]=hashlib.sha256(args.subset.read_bytes()).hexdigest()
        else:
            summary["subset_status"]="withheld: full verified parse coverage required"
    except Exception as exc:
        summary["error"]=type(exc).__name__+": "+str(exc)[:300]
    args.output.write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k not in ("files","manifest")},indent=2))
    return 0 if summary["status"]=="complete" else 2

if __name__=="__main__": sys.exit(main())
