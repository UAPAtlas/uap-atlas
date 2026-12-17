#!/usr/bin/env python3
"""Retrospective track-corridor test. No physical target identity inferred."""
import argparse, hashlib, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
ap=argparse.ArgumentParser()
ap.add_argument('archive',type=Path)
ap.add_argument('--out',type=Path,default=Path('phase14-results.json'))
args=ap.parse_args()
with zipfile.ZipFile(args.archive) as z:
    raw=z.read('stephenville-ftw-qys-region.csv.gz')
    digest=hashlib.sha256(raw).hexdigest()
    if digest!='f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a':
        raise ValueError("Input checksum mismatch")
    d=pd.read_csv(z.open('stephenville-ftw-qys-region.csv.gz'),compression='gzip',dtype={'mode3_original':str})
d['t']=(pd.to_datetime(d.utc,utc=True,format='mixed')-pd.Timestamp('2008-01-09T01:20:00Z')).dt.total_seconds()
d['x']=(d.lon_deg+98.4)*111.195*np.cos(np.radians(32))
d['y']=(d.lat_deg-32)*111.195
ids={'FTW':[40761,42223,46286],'QYS':[45068,46451,51616]}
a=d[d.file.str.contains('0100') & d.kind.eq('Sch') & ((d.site.eq('FTW')&d.source_line.isin(ids['FTW']))|(d.site.eq('QYS')&d.source_line.isin(ids['QYS'])))].copy()
assert len(a)==6
coef=np.linalg.lstsq(np.c_[np.ones(len(a)),a.t],a[['x','y']],rcond=None)[0]
def summary(g):
    c=np.linalg.lstsq(np.c_[np.ones(len(g)),g.t],g[['x','y']],rcond=None)[0]
    r=g[['x','y']].to_numpy()-np.c_[np.ones(len(g)),g.t]@c
    return {'n':len(g),'mph':float(np.linalg.norm(c[1])*3600/1.609344),'bearing':float(np.degrees(np.arctan2(c[1,0],c[1,1]))%360),'rms_km':float(np.sqrt(np.mean(np.sum(r*r,axis=1))))}
d['res']=np.linalg.norm(d[['x','y']].to_numpy()-np.c_[np.ones(len(d)),d.t]@coef,axis=1)
b=d[d.kind.isin(['Bcn','Reinf'])&d.mode3_original.notna()&d.mode_c_original.notna()&~d.mode3_original.isin(['1200','0000','7000','7700','7600','7500'])&d.t.between(-1800,1500)].copy()
cal=[]
for code,g in b.groupby('mode3_original'):
    q=g[g.site.eq('QYS')].sort_values('t')
    f=g[g.site.eq('FTW')].sort_values('t')
    ts=q.t.to_numpy()
    for _,r in f.iterrows():
        j=np.searchsorted(ts,r.t)
        if j==0 or j==len(q):continue
        lo,hi=q.iloc[j-1],q.iloc[j]
        gap=hi.t-lo.t
        if gap<=0 or r.t-lo.t>15 or hi.t-r.t>15 or max(abs(lo.mode_c_original-r.mode_c_original),abs(hi.mode_c_original-r.mode_c_original))>300:continue
        v=np.array([hi.x-lo.x,hi.y-lo.y])/gap
        if np.linalg.norm(v)*3600/1.609344>750:continue
        pos=np.array([lo.x,lo.y])+v*(r.t-lo.t)
        delta=np.array([r.x,r.y])-pos
        if np.linalg.norm(delta)>5:continue
        cal.append({'code':code,'t':r.t,'x':r.x,'y':r.y,'dx':delta[0],'dy':delta[1],'km':np.linalg.norm(delta)})
c=pd.DataFrame(cal)
def calstats(g):
    if len(g)==0:return {'n':0}
    return {'n':len(g),'codes':g.code.nunique(),'median_dx_km':g.dx.median(),'median_dy_km':g.dy.median(),'median_km':g.km.median(),'p90_km':g.km.quantile(.9),'p95_km':g.km.quantile(.95),'per_code_median_km':g.groupby('code').km.median().median()}
local=c[c.x.between(-.1*111.195*np.cos(np.radians(32)),.2*111.195*np.cos(np.radians(32)))&c.y.between(-.15*111.195,.1*111.195)]
sch=d[d.kind.eq('Sch')&d.t.between(0,900,inclusive='left')].copy()
h=sch[sch.res.le(2)].copy()
h['anchor']=h.index.isin(a.index)
beacon=d[d.kind.isin(['Bcn','Reinf'])]
bt=beacon.t.to_numpy()
bp=beacon[['x','y']].to_numpy()
h['nearby_beacon_count']=[int(np.sum((np.abs(bt-r.t)<=20)&(np.linalg.norm(bp-np.array([r.x,r.y]),axis=1)<=3))) for _,r in h.iterrows()]
controls=[]
for offset in [0,-1200,-900,-600,-300,-120,-60,60,120,300,600,900,1200]:
    s=d[d.kind.eq('Sch')&d.t.between(offset,offset+900,inclusive='left')].copy()
    res=np.linalg.norm(s[['x','y']].to_numpy()-np.c_[np.ones(len(s)),s.t-offset]@coef,axis=1)
    controls.append({'offset_s':offset,'all_primary_rows':len(s),'counts':{str(k):int(np.sum(res<=k)) for k in [.5,1,2]}})
keys=['file','source_line','site','utc','lat_deg','lon_deg','RL','res','anchor','nearby_beacon_count']
res={'input_sha256':digest,'calibration':{'criteria':'Same non-generic Mode 3 code, bracketed interpolation <=15 s each side, Mode C within 300 ft, segment <=750 mph, rough proximity <=5 km; not verified unique identity or unbiased calibration. 00:50–01:45 UTC.','broad':calstats(c),'local':calstats(local)},'anchor_fit':summary(a),'corridor':{'window':'01:20–01:35 UTC','anchor_count':6,'counts':{str(k):{'all':int(h.res.le(k).sum()),'additional':int((h.res.le(k)&~h.anchor).sum())} for k in [.5,1,2]},'rows':h[keys].sort_values('utc').to_dict('records'),'fit_all_within_1km':summary(h[h.res.le(1)]),'controls':controls},'limitations':['Outcome-informed corridor and thresholds; controls descriptive, not p-values.','Interpolation residual is a conditional coded-traffic agreement estimate, not an instrument calibration or uncertainty model.','Sparse primary returns with no altitude; no physical identity or continuous track proven.','No nearby beacon does not eliminate untranspondered aircraft, clutter or other alternatives.']}
args.out.write_text(json.dumps(res,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x))+'\n')
print(json.dumps({**res,'corridor':{k:v for k,v in res['corridor'].items() if k!='rows'}},indent=2))
