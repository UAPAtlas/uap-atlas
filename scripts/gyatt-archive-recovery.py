#!/usr/bin/env python3
"""Bounded public-document acquisition; no archive contacts."""
import urllib.request, pathlib, hashlib, json
from concurrent.futures import ThreadPoolExecutor
out=pathlib.Path("gyatt-recovery");out.mkdir(exist_ok=True)
urls={
"bluebook-8721949":"https://files.bluebookfiles.org/pdfs/1964.11%20-%208721949%20-%20Atlantic%20Ocean18%2010N66%2012W.pdf",
"commons-8721949":"https://upload.wikimedia.org/wikipedia/commons/b/bb/Project_Blue_Book_report_-_1964-11-8721949-AtlanticOcean18-10N66-12W.pdf",
"nicap-docs1":"https://www.nicap.org/docs/641120puertorico_docs1.pdf",
"nicap-docs2":"https://www.nicap.org/docs/641120puertorico_docs2.pdf",
"nicap-docs3":"https://www.nicap.org/docs/641120puertorico_docs3.pdf",
"nicap-index":"https://www.nicap.org/641119ussgyatt_dir.htm",
"rullan-report":"https://www.nicap.org/reports/641120ussgyatt_report.htm"
}
def fetch(item):
 name,url=item; r={"name":name,"url":url}
 try:
  req=urllib.request.Request(url,headers={"User-Agent":"Honey Dew archival research/1.0"})
  with urllib.request.urlopen(req,timeout=40) as f:
   b=f.read(30_000_001);r["final_url"]=f.geturl()
  if len(b)>30_000_000:raise ValueError("size limit")
  pdf=b.startswith(b"%PDF-")
  if url.endswith(".pdf") and not pdf:raise ValueError("not PDF")
  p=out/(name+(".pdf" if pdf else ".html"));p.write_bytes(b)
  r.update(status="retrieved",bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),file=p.name)
 except Exception as e:r.update(status="failed",error=str(e)[:300])
 return r
with ThreadPoolExecutor(max_workers=4) as pool:r=list(pool.map(fetch,urls.items()))
(out/"manifest.json").write_text(json.dumps(r,indent=2))
print(json.dumps(r,indent=2))
if not any(x["status"]=="retrieved" and x["file"].endswith(".pdf") for x in r):raise SystemExit(2)
