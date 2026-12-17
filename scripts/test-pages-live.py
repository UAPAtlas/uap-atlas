#!/usr/bin/env python3
"""Inspect the deployed project URL, not a localhost checkout."""
import argparse, hashlib, json, time, urllib.error, urllib.request
from urllib.parse import urljoin
p=argparse.ArgumentParser()
p.add_argument("--base",default="https://uapatlas.github.io/uap-atlas/")
p.add_argument("--revision")
p.add_argument("--attempts",type=int,default=1)
args=p.parse_args()
paths=["","v2/","v2/index.html","v2/workspace.mjs","v2/intelligence.mjs","v2/intake.mjs","v2/model.mjs","correlation-intelligence.mjs","atlas-data.json","blackfile-analysis.json","image-derivatives.json"]
def probe(path):
    url=urljoin(args.base,path)
    if args.revision: url+=("?rev="+args.revision)
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"UAP Atlas production smoke check","Cache-Control":"no-cache"})
        with urllib.request.urlopen(req,timeout=15) as r:
            data=r.read(20_000_001)
            if len(data)>20_000_000:raise ValueError("response too large")
            out={"path":path or "(root)","status":r.status,"url":r.geturl(),"type":r.headers.get("Content-Type",""),"size":len(data),"sha256":hashlib.sha256(data).hexdigest()}
            if path.endswith(".mjs"):out["valid"]="javascript" in out["type"].lower() and not data.lstrip().startswith(b"<")
            elif path.endswith(".json"):
                obj=json.loads(data);out["valid"]=isinstance(obj,dict)
                if path=="atlas-data.json":out["cases"]=len(obj.get("cases",[]));out["valid"]=out["valid"] and out["cases"]>0
            else:
                out["valid"]=b"UAP Atlas" in data or b"UAP Case Atlas" in data
                if path.startswith("v2/") and args.revision:out["valid"]=out["valid"] and args.revision.encode() in data
            return out
    except urllib.error.HTTPError as e:return {"path":path,"status":e.code,"valid":False,"error":str(e)}
    except Exception as e:return {"path":path,"valid":False,"error":str(e)}
for attempt in range(args.attempts):
    result=[probe(path) for path in paths]
    print(json.dumps({"attempt":attempt+1,"results":result},indent=2),flush=True)
    if all(row.get("valid") for row in result):raise SystemExit(0)
    if attempt+1<args.attempts:time.sleep(10)
raise SystemExit(1)
