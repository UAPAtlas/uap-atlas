#!/usr/bin/env python3
"""Date-specific radiosonde fetch; preserve responses for verification."""
import urllib.request,urllib.parse,pathlib,json,hashlib
from concurrent.futures import ThreadPoolExecutor
out=pathlib.Path("phase17-soundings");out.mkdir(exist_ok=True)
dates=["2008-01-08T12:00:00Z","2008-01-09T00:00:00Z","2008-01-09T12:00:00Z"]
requests=[]
for ts in dates:
    for st in ["KFWD","KMAF","KDRT"]:
        requests.append(("IEM",st,ts,"https://mesonet.agron.iastate.edu/json/raob.py?"+urllib.parse.urlencode({"station":st,"ts":ts})))
    requests.append(("UWYO","72249",ts,"https://weather.uwyo.edu/wsgi/sounding?"+urllib.parse.urlencode({"datetime":ts.replace("T"," ").rstrip("Z"),"id":"72249","type":"TEXT:LIST"})))
def retrieve(x):
    provider,station,ts,url=x; result={"provider":provider,"station":station,"requested_utc":ts,"url":url}
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"UAP Atlas historical weather research"})
        with urllib.request.urlopen(req,timeout=40) as r:
            b=r.read(2_000_001)
            result["response_type"]=r.headers.get("Content-Type")
        if len(b)>2_000_000:raise ValueError("response too large")
        name=provider+"-"+station+"-"+ts.replace(":","")+(".json" if provider=="IEM" else ".html")
        (out/name).write_bytes(b)
        result.update(status="retrieved; inspect data",file=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        if provider=="IEM":
            j=json.loads(b);result["profile_count"]=len(j.get("profiles",[]))
            result["levels"]=[len(p.get("profile",[])) for p in j.get("profiles",[])]
    except Exception as e:result.update(status="failed",error=str(e)[:300])
    return result
with ThreadPoolExecutor(max_workers=4) as pool: results=list(pool.map(retrieve,requests))
(out/"manifest.json").write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
