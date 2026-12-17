#!/usr/bin/env python3
"""Bounded public archive acquisition. No external custodian contact."""
import hashlib,json,pathlib,re,urllib.request,concurrent.futures
OUT=pathlib.Path("gyatt-recovery");OUT.mkdir(exist_ok=True)
SOURCES={
"bluebook-8721949.pdf":("https://files.bluebookfiles.org/pdfs/1964.11%20-%208721949%20-%20Atlantic%20Ocean18%2010N66%2012W.pdf",80_000_000),
"nara-597821.json":("https://catalog.archives.gov/medialz/bulk-downloads/uaps/JSON/catalog-export-597821.json",120_000_000),
"nara-23857160.json":("https://catalog.archives.gov/medialz/bulk-downloads/uaps/JSON/catalog-export-23857160.json",20_000_000),
"nara-595466.json":("https://catalog.archives.gov/medialz/bulk-downloads/uaps/JSON/catalog-export-595466.json",20_000_000),
}
def fetch(item):
 name,(url,cap)=item; result={"name":name,"url":url,"status":"unavailable"}
 try:
  req=urllib.request.Request(url,headers={"User-Agent":"UAP Atlas historical archive research"})
  with urllib.request.urlopen(req,timeout=45) as r:
   data=r.read(cap+1);result["final_url"]=r.geturl()
  if len(data)>cap:raise ValueError("response exceeds configured limit")
  if name.endswith(".pdf"):
   if not data.startswith(b"%PDF"):raise ValueError("invalid PDF signature")
   (OUT/name).write_bytes(data)
  else:
   obj=json.loads(data)
   # Preserve small metadata files; extract contextual matches from larger ones.
   matches=[]
   def walk(x):
    if isinstance(x,dict):
     simple=" ".join(str(v) for v in x.values() if isinstance(v,(str,int)))
     if re.search(r"8721949|gyatt|18[- .]10.{0,30}66[- .]12|atlantic ocean.{0,50}1964",simple,re.I):
      matches.append(x)
     for v in x.values():
      if isinstance(v,(dict,list)):walk(v)
    elif isinstance(x,list):
     for v in x:walk(v)
   walk(obj)
   (OUT/(name+".matches.json")).write_text(json.dumps(matches[:100],indent=2))
   result["matching_objects"]=len(matches)
   if len(data)<=5_000_000:(OUT/name).write_bytes(data)
  result.update(status="verified format",bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
 except Exception as e:result["error"]=str(e)[:500]
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:r=list(pool.map(fetch,SOURCES.items()))
(OUT/"manifest.json").write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
