#!/usr/bin/env python3
"""Reconstruct Phase16 search from Phase17 retained algorithm and recorded Phase16 parameters."""
import argparse,hashlib,io,json,zipfile,math
from pathlib import Path
import numpy as np,pandas as pd
from numba import njit
from scipy.spatial import cKDTree
SHA='f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a'
@njit(cache=True)
def vote(t,x,y,vel):
    n=320;origin=320.;counts=np.zeros(n*n,np.int32);touch=np.empty(len(t),np.int32);out=np.empty((len(vel)*2,4))
    for j in range(len(vel)):
        vx,vy=vel[j]
        for k in range(2):
            nt=0;best=0;bid=-1
            for i in range(len(t)):
                ix=int(math.floor((x[i]-vx*t[i]+origin+k)/2));iy=int(math.floor((y[i]-vy*t[i]+origin+k)/2))
                if ix<0 or ix>=n or iy<0 or iy>=n:continue
                z=ix*n+iy
                if counts[z]==0:touch[nt]=z;nt+=1
                counts[z]+=1
                if counts[z]>best:best=counts[z];bid=z
            out[2*j+k]=np.array([best,j,(bid//n+.5)*2-origin-k,(bid%n+.5)*2-origin-k])
            for i in range(nt):counts[touch[i]]=0
    return out
def search(d,ch,vel):
    z=(d if ch=='both' else d[d.site==ch]).sort_values('t');ts=z.t.to_numpy();xy=z[['x','y']].to_numpy();ids=z.rid.to_numpy();cand=[];stats={'windows':0,'velocity_offset_tests':0,'refined_seeds':0}
    for dur in [900,1800,3600,5400]:
        starts=list(range(0,14400-dur+1,dur//2));starts=sorted(set(starts+[14400-dur]))
        for start in starts:
            a,b=np.searchsorted(ts,[start,start+dur]);t=ts[a:b]-start;pos=xy[a:b]
            if len(t)<8:continue
            votes=vote(t,pos[:,0],pos[:,1],vel);stats['windows']+=1;stats['velocity_offset_tests']+=len(votes)
            for i in np.lexsort((np.arange(len(votes)),-votes[:,0]))[:32]:
                count,j,x,y=votes[i]
                if count<8:continue
                v=vel[int(j)].copy();x0=np.array([x,y]);ok=True
                for _ in range(3):
                    res=np.linalg.norm(pos-(x0+t[:,None]*v),axis=1);sel=np.flatnonzero(res<=1.5)
                    if len(sel)<8 or np.ptp(t[sel])<120:ok=False;break
                    x0,v=np.linalg.lstsq(np.c_[np.ones(len(sel)),t[sel]],pos[sel],rcond=None)[0]
                if not ok:continue
                res=np.linalg.norm(pos-(x0+t[:,None]*v),axis=1);sel=np.flatnonzero(res<=1.5);speed=float(np.linalg.norm(v)*3600/1.609344);bins=len(np.unique(np.floor(t[sel]/30)))
                if len(sel)<8 or np.ptp(t[sel])<120 or bins<5 or not 15<=speed<=100:continue
                stats['refined_seeds']+=1
                cand.append(dict(n=len(sel),bins30=bins,span_s=float(np.ptp(t[sel])),mph=speed,bearing=float(np.degrees(np.arctan2(v[0],v[1]))%360),rms_km=float(np.sqrt(np.mean(res[sel]**2))),ids=sorted(map(int,ids[a:b][sel])),window_start_s=start,window_duration_s=dur,start_s=float(t[sel].min()+start),end_s=float(t[sel].max()+start),seed_votes=int(count)))
    cand.sort(key=lambda m:(-m['bins30'],-m['span_s'],-m['n'],m['rms_km']));keep=[];sets=[]
    for m in cand:
        s=set(m['ids'])
        if any(len(s&u)>=.5*min(len(s),len(u)) for u in sets):continue
        keep.append(m);sets.append(s)
    return keep,stats
def main():
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--previous',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--controls',type=int,default=12);p.add_argument('--grid',type=int,default=10);args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    vel=np.array([(a,b) for a in range(-160,161,args.grid) for b in range(-160,161,args.grid) if 15*1.609344<=math.hypot(a,b)<=100*1.609344],dtype=float)/3600
    with zipfile.ZipFile(args.archive) as z:raw=z.read('stephenville-ftw-qys-region.csv.gz')
    assert hashlib.sha256(raw).hexdigest()==SHA
    df=pd.read_csv(io.BytesIO(raw),compression='gzip',dtype={'mode3_original':str});df['t']=(pd.to_datetime(df.utc,format='mixed',utc=True)-pd.Timestamp('2008-01-08T22:00:00Z')).dt.total_seconds();df=df[df.t.between(0,14400,inclusive='left')].copy();df['rid']=np.arange(len(df));df['x']=(df.lon_deg+98.25)*94.3;df['y']=(df.lat_deg-32.05)*111.2
    d=df[df.kind.eq('Sch')].copy();be=df[df.kind.isin(['Bcn','Reinf'])].copy();lookup=df.set_index('rid');out={};controls=[]
    for ch in ['FTW','QYS','both']:
        tracks,stats=search(d,ch,vel);out[ch]={'tracks':tracks,'search':stats};print(ch,len(tracks),[(x['n'],x['bins30'],round(x['mph'],1)) for x in tracks[:5]],flush=True)
    prev=pd.read_csv(args.previous);long=set(zip(prev.file,prev.source_line));short=set([('FTW_09Jan2008_0100.txt',x) for x in [40761,42223,46286,47689]]+[('QYS_09Jan2008_0100.txt',x) for x in [45068,46451,51616,41247,43338,45413,47143]])
    tree=cKDTree(be[['x','y']].to_numpy());bt=be.t.to_numpy();rowsout=[]
    for ch,o in out.items():
        for i,m in enumerate(o['tracks']):
            rows=lookup.loc[m['ids']].sort_values('t');keys=set(zip(rows.file,rows.source_line));m['overlap_long_190']=len(keys&long);m['overlap_dublin_11']=len(keys&short);m['sites']=rows.site.value_counts().to_dict();near=[]
            for _,r in rows.iterrows():
                js=tree.query_ball_point([r.x,r.y],3);near.append(any(abs(bt[j]-r.t)<=20 for j in js))
            m['beacon_nearby_count']=sum(near)
            for (_,r),nb in zip(rows.iterrows(),near):rowsout.append(dict(channel=ch,rank=i+1,file=r.file,source_line=r.source_line,site=r.site,utc=r.utc,lat_deg=r.lat_deg,lon_deg=r.lon_deg,RL=r.RL,nearby_beacon=nb))
    for seed in range(16001,16001+args.controls):
        z=d.copy();rng=np.random.default_rng(seed)
        for _,g in z.groupby(['site',z.t//1800]):z.loc[g.index,'t']=rng.permutation(g.t.to_numpy())
        row={'seed':seed}
        for ch in ['FTW','QYS','both']:
            tracks,stats=search(z,ch,vel);row[ch]={'n_tracks':len(tracks),'max_bins30':max([m['bins30'] for m in tracks],default=0),'max_rows':max([m['n'] for m in tracks],default=0),'max_span_s':max([m['span_s'] for m in tracks],default=0)}
        controls.append(row);print('control',seed,row,flush=True)
    summary={'status':'reconstructed from preserved Phase17 algorithm and Phase16 method; not original ZIP','input_sha256':SHA,'primary_rows':d.site.value_counts().to_dict(),'region':'previously selected FTW/QYS rectangle; not full archive','window_s':[0,14400],'speed_mph':[15,100],'grid_step_kmh':args.grid,'velocity_grid_count':len(vel),'windows_s':[900,1800,3600,5400],'cell_km':2,'grid_offsets_km':[0,1],'top_seeds_per_window':32,'refine_radius_km':1.5,'minimum_30s_bins':5,'minimum_span_s':120,'results':out,'shuffled_controls':controls,'limitations':['Region and slow-speed class selected retrospectively; search stage uses no witness location or published trajectory.','Bounded grid and top-seed search, not exhaustive; linear models miss curved and fast tracks.','Within-site half-hour timestamp shuffling destroys ordinary tracks too; not anomaly null or significance test.','Overlapping windows and deduplication heuristic; counts not independent physical objects.','No altitude or physical identity; nearby beacon not unique attribution.']}
    (args.out/'phase16-results.json').write_text(json.dumps(summary,indent=2,default=lambda x:x.item() if hasattr(x,'item') else str(x))+'\n');pd.DataFrame(rowsout).to_csv(args.out/'phase16-track-rows.csv',index=False)
if __name__=='__main__':main()
