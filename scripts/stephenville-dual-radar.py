#!/usr/bin/env python3
"""Reproduce Phase 13 from the verified regional extract, not raw RF waveforms."""
import argparse, hashlib, itertools, json, math
from pathlib import Path
import numpy as np
import pandas as pd
ap=argparse.ArgumentParser()
ap.add_argument("extract",type=Path)
ap.add_argument("--output",type=Path,default=Path("dual-radar-screen.json"))
args=ap.parse_args()
digest=hashlib.sha256(args.extract.read_bytes()).hexdigest()
if digest!="f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a":
    raise ValueError("unexpected verified regional extract checksum")
d=pd.read_csv(args.extract,dtype={"mode3_original":str})
d["t"]=(pd.to_datetime(d.utc,utc=True)-pd.Timestamp("2008-01-08T22:00:00Z")).dt.total_seconds()
d=d[(d.t>=0)&(d.t<14400)].drop_duplicates(subset=["site","utc","kind","range_original","azimuth_original","mode_c_original","mode3_original","lat_deg","lon_deg","RL"])
roi=d[d.lat_deg.between(31.85,32.10)&d.lon_deg.between(-98.5,-98.2)&(d.kind=="Sch")]
start,end=11700,12900
A=roi[(roi.site=="FTW")&roi.t.between(start,end,inclusive="left")].sort_values("t").reset_index(drop=True)
B=roi[roi.site=="QYS"].sort_values("t").reset_index(drop=True)
def distance(a,b):
    lat1,lat2=np.radians([a.lat_deg,b.lat_deg])
    h=np.sin((lat1-lat2)/2)**2+np.cos(lat1)*np.cos(lat2)*np.sin(np.radians(a.lon_deg-b.lon_deg)/2)**2
    return float(6371.0088*2*np.arcsin(np.sqrt(np.clip(h,0,1))))
def match(shift):
    b=B[(B.t>=start+shift)&(B.t<end+shift)].reset_index(drop=True)
    at=A.t.to_numpy();bt=b.t.to_numpy()-shift;rows=[]
    for i,x in enumerate(at):
        for j in range(np.searchsorted(bt,x-20),np.searchsorted(bt,x+20,side="right")):
            km=distance(A.iloc[i],b.iloc[j])
            if km<=2:rows.append((i,j,abs(x-bt[j]),km))
    grid=[]
    for t,k in itertools.product([5,10,20],[.5,1,2]):
        hits=[r for r in rows if r[2]<=t and r[3]<=k]
        grid.append(dict(seconds=t,km=k,pairs=len(hits),ftw_unique=len({r[0] for r in hits}),qys_unique=len({r[1] for r in hits})))
    keys=["file","source_line","utc","lat_deg","lon_deg","RL"]
    pairs=[{"ftw":A.iloc[i][keys].to_dict(),"qys":b.iloc[j][keys].to_dict(),"dt_s":round(t,3),"distance_km":round(k,4)} for i,j,t,k in rows] if shift==0 else []
    return dict(shift_seconds=shift,ftw_rows=len(A),qys_rows=len(b),all_possible_pairs=len(A)*len(b),grid=grid,pairs=pairs)
results=[match(i) for i in [0,-1200,-600,-300,-120,-60,60,120,300,600,1200]]
for pair in results[0]["pairs"]:
    a=pair["ftw"];t=(pd.Timestamp(a["utc"])-pd.Timestamp("2008-01-08T22:00:00Z")).total_seconds()
    z=d[(abs(d.t-t)<=20)&(d.kind!="Sch")].copy()
    lat1=np.radians(a["lat_deg"]);lat2=np.radians(z.lat_deg)
    h=np.sin((lat1-lat2)/2)**2+np.cos(lat1)*np.cos(lat2)*np.sin(np.radians(a["lon_deg"]-z.lon_deg)/2)**2
    z["distance_km"]=6371.0088*2*np.arcsin(np.sqrt(np.clip(h,0,1)))
    pair["beacon_neighborhood"]=z[z.distance_km<=3][["file","source_line","site","utc","kind","mode3_original","mode_c_original","distance_km"]].fillna("").to_dict("records")
late=[p for p in results[0]["pairs"] if p["ftw"]["utc"]>="2008-01-09T01:20" and not p["beacon_neighborhood"]]
f=pd.DataFrame([{**p[k],"site":k.upper()} for p in late for k in ("ftw","qys")])
fit={}
if len(f)>=3:
    f["t"]=(pd.to_datetime(f.utc)-pd.Timestamp("2008-01-09T01:20:00Z")).dt.total_seconds()
    f["x"]=111.195*np.cos(np.radians(32))*(f.lon_deg+98.4);f["y"]=111.195*(f.lat_deg-32)
    for name,g in [("combined",f),*f.groupby("site")]:
        if len(g)<2:continue
        X=np.column_stack((np.ones(len(g)),g.t));Y=g[["x","y"]].to_numpy()
        coef=np.linalg.lstsq(X,Y,rcond=None)[0];res=Y-X@coef
        fit[name]={"n":len(g),"conditional_mph":float(np.linalg.norm(coef[1])*3600/1.609344),"bearing_deg":float(np.degrees(np.arctan2(coef[1,0],coef[1,1]))%360),"rms_km":float(np.sqrt(np.mean(np.sum(res**2,axis=1))))}
out={"input_sha256":digest,"window_utc":["2008-01-09T01:15:00Z","2008-01-09T01:35:00Z"],"region":{"lat":[31.85,32.10],"lon":[-98.5,-98.2]},"results":results,"exploratory_followup":{"late_pairs":len(late),"constant_velocity_fit":fit},"limitations":["Proximity is not identity.","Time-shift controls are descriptive, not significance tests.","Selected sparse fit, not a reconstructed track.","No altitude or calibration."]}
args.output.write_text(json.dumps(out,default=lambda x:x.item() if hasattr(x,"item") else str(x),indent=2)+"\n")
print(json.dumps({"grid":results[0]["grid"],"late_pairs":len(late),"fit":fit},indent=2))
