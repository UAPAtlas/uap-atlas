#!/usr/bin/env python3
"""Audit transcribed Gyatt scan tables; no physical target association inferred."""
import csv, datetime, math, pathlib
p=pathlib.Path(__file__).resolve().parent.parent/"research/results/gyatt-scope-tables.csv"
rows=list(csv.DictReader(p.open()))
def seconds(r):
    t=datetime.time.fromisoformat(r["clock_local"]); return 3600*t.hour+60*t.minute+t.second
def dist(a,b):
    r,s=float(a["table54_range_nm"]),float(b["table54_range_nm"])
    return math.sqrt(r*r+s*s-2*r*s*math.cos(math.radians(float(a["table54_bearing_deg"])-float(b["table54_bearing_deg"]))))
last=None
print("frame,dt_overlay_s,overlay_knots,prior_polar_frame,polar_dt_s,polar_knots")
for i,r in enumerate(rows):
    dt=seconds(r)-seconds(rows[i-1]) if i else 0
    over=float(r["overlay_increment_nm"])*3600/dt if dt else None
    polar=dist(last,r)*3600/(seconds(r)-seconds(last)) if last and r["table54_range_nm"] else None
    print(r["frame"],dt,over,last["frame"] if polar is not None else "",seconds(r)-seconds(last) if polar is not None else "",polar,sep=",")
    if r["table54_range_nm"]:last=r
for lo,hi in [(739,752),(752,758),(756,758)]:
    a,b=[next(i for i,r in enumerate(rows) if int(r["frame"])==n) for n in (lo,hi)]
    ts=seconds(rows[b])-seconds(rows[a])
    seg=rows[a:b+1]; valid=[r for r in seg if r["table54_range_nm"]]
    print(lo,hi,ts,"overlay",sum(float(r["overlay_increment_nm"]) for r in seg[1:])*3600/ts,"polar",sum(dist(x,y) for x,y in zip(valid,valid[1:]))*3600/ts)
