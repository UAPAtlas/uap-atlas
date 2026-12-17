#!/usr/bin/env python3
"""Reconstructed Phase 15 from documented method. Not the original ZIP."""
import argparse,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np,pandas as pd
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--out',type=Path,required=True);args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(args.archive) as z:raw=z.read('stephenville-ftw-qys-region.csv.gz')
sha=hashlib.sha256(raw).hexdigest();assert sha=='f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a'
d=pd.read_csv(io.BytesIO(raw),compression='gzip',dtype={'mode3_original':str});d['t']=(pd.to_datetime(d.utc,format='mixed',utc=True)-pd.Timestamp('2008-01-09T00:51:00Z')).dt.total_seconds()
t=np.array([0,720,1140,2460,4140]);p=np.array([[-98.422,32.029],[-98.279,31.976],[-98.193,31.938],[-97.94,31.815],[-97.67,31.676]])
X,Y=94.3,111.2
def dist(a,lon,lat):return np.hypot((a.lon_deg-lon)*X,(a.lat_deg-lat)*Y)
def window(site,offset=0):
 a=d[(d.site==site)&(d.kind=='Sch')&d.t.between(offset,offset+4140,inclusive='left')].copy().sort_values('t')
 a['corridor_km']=dist(a,np.interp(a.t-offset,t,p[:,0]),np.interp(a.t-offset,t,p[:,1]));return a
f=window('FTW');q=window('QYS');g=f[f.corridor_km<=2].copy()
g['delta_s']=g.t.diff();g['conditional_pair_mph']=np.hypot(g.lon_deg.diff()*X,g.lat_deg.diff()*Y)/g.delta_s*3600/1.609344
be=d[d.kind.isin(['Bcn','Reinf'])];neighbors=[];pairs=[]
for _,a in g.iterrows():
 v=be[abs(be.t-a.t)<=20].copy();v['distance_km']=dist(v,a.lon_deg,a.lat_deg)
 for _,b in v[v.distance_km<=3].iterrows():neighbors.append({'ftw_file':a.file,'ftw_line':int(a.source_line),'ftw_utc':a.utc,'neighbor_file':b.file,'neighbor_line':int(b.source_line),'neighbor_utc':b.utc,'kind':b.kind,'code':str(b.mode3_original),'distance_km':float(b.distance_km)})
 v=q[abs(q.t-a.t)<=20].copy();v['distance_km']=dist(v,a.lon_deg,a.lat_deg)
 for _,b in v[v.distance_km<=2].iterrows():pairs.append({'ftw_utc':a.utc,'qys_utc':b.utc,'distance_km':float(b.distance_km)})
cols=['file','source_line','site','utc','lat_deg','lon_deg','RL','corridor_km','delta_s','conditional_pair_mph'];g[cols].to_csv(args.out/'candidate-190.csv',index=False)
linear=dist(f,np.interp(f.t,[0,4140],p[[0,-1],0]),np.interp(f.t,[0,4140],p[[0,-1],1]))
controls=[]
for o in [-3600,-1800,-900,-600,-300,-120,-60,0]:
 a=window('FTW',o);controls.append({'shift_s':o,'all_sch':len(a),'within_1km':int((a.corridor_km<=1).sum()),'within_2km':int((a.corridor_km<=2).sum())})
u=g[g.t.between(2400,2520)];short=[]
for _,a in u.iterrows():
 for _,b in u.iterrows():
  dt=b.t-a.t
  if 25<=dt<=35:short.append({'from':a.utc,'to':b.utc,'elapsed_s':float(dt),'conditional_mph':float(np.hypot((b.lon_deg-a.lon_deg)*X,(b.lat_deg-a.lat_deg)*Y)/dt*3600/1.609344)})
net=float(np.hypot((g.lon_deg.iloc[-1]-g.lon_deg.iloc[0])*X,(g.lat_deg.iloc[-1]-g.lat_deg.iloc[0])*Y));span=float(g.t.iloc[-1]-g.t.iloc[0])
s={'status':'reconstructed from documented Phase 15 method; not original ZIP','input_sha256':sha,'all_primary':{'FTW':len(f),'QYS':len(q)},'threshold_counts':[{'km':r,'FTW':int((f.corridor_km<=r).sum()),'QYS':int((q.corridor_km<=r).sum())} for r in [.25,.5,1,2,3,5]],'first':g.iloc[0][cols[:7]].to_dict(),'last':g.iloc[-1][cols[:7]].to_dict(),'span_s':span,'net_displacement_km':net,'conditional_net_mph':net/span*3600/1.609344,'largest_gap':{'before':g.utc.shift().loc[g.delta_s.idxmax()],'after':g.utc.loc[g.delta_s.idxmax()],'seconds':float(g.delta_s.max())},'maximum_adjacent_pair':g.loc[g.conditional_pair_mph.idxmax(),cols].to_dict(),'neighbors':neighbors,'qys_pairs':pairs,'controls':controls,'endpoint_only_counts':{str(r):int((linear<=r).sum()) for r in [.5,1,2,3,5]},'near_1932_local_25_35s_pairs':sorted(short,key=lambda a:a['conditional_mph'],reverse=True),'limitations':['Retrospective graph-guided selection; no physical association, altitude or significance inferred.']}
(args.out/'phase15-results.json').write_text(json.dumps(s,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x))+'\n')
assert len(g)==190
print('Phase 15:',len(g),span,s['conditional_net_mph'],s['largest_gap'],s['maximum_adjacent_pair']['conditional_pair_mph'])
