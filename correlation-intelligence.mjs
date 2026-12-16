// UAP Atlas correlation screening. Pure, dependency-free; no origin inference.
function precise(c){
 const t=c.temporal||{},g=c.geospatial||{},p=g.geometry?.coordinates;
 const stamp=x=>typeof x==="string"&&/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2})$/.test(x)?Date.parse(x):NaN;
 if(!["single-event","multi-phase-event","single-event-multi-phase"].includes(t.eventForm))return {reason:"not a bounded single event"};
 if(!["minute","second"].includes(t.precision))return {reason:"time precision or conflict"};
 let start=stamp(t.startDateTime),end=stamp(t.endDateTime);
 if(!Number.isFinite(end)&&t.endDateTime==null&&Number.isFinite(t.durationSeconds)&&t.durationSeconds>=0)end=start+t.durationSeconds*1000;
 if(!Number.isFinite(start)||!Number.isFinite(end)||end<start||end-start>86400000)return {reason:"missing or broad timestamp interval"};
 if(!["event-location","event-site"].includes(g.role)||g.geometry?.type!=="Point"||!Array.isArray(p)||p.length!==2||!p.every(Number.isFinite)||Math.abs(p[0])>180||Math.abs(p[1])>90||!Number.isFinite(g.uncertaintyKm)||g.uncertaintyKm<0||g.uncertaintyKm>25)return {reason:"missing or approximate event point"};
 return {start,end,p,uncertainty:g.uncertaintyKm};
}

function distance(a,b){const rad=Math.PI/180,dl=(b[0]-a[0])*rad,dp=(b[1]-a[1])*rad;const h=Math.sin(dp/2)**2+Math.cos(a[1]*rad)*Math.cos(b[1]*rad)*Math.sin(dl/2)**2;return 6371*2*Math.asin(Math.sqrt(Math.min(1,Math.max(0,h))));}

function tags(c,kind){return [...new Set((c.phenomena?.[kind]||[]).filter(x=>typeof x==="string").map(x=>x.trim().toLowerCase()).filter(x=>x&&!["not established","unresolved","series index","object-unspecified"].includes(x)))];}

function analyzeAtlas(data,{hours=1,km=100}={}){
 if(!Array.isArray(data?.cases))throw new Error("Atlas cases missing");if(!Number.isFinite(hours)||hours<0||!Number.isFinite(km)||km<0)throw new Error("Invalid screen bounds");
 const cases=data.cases, eligible=[],excluded={},pairs=[],groups={shapes:new Map(),motion:new Map()}; const ids=new Set();
 for(const c of cases){if(!c.id||ids.has(c.id))throw new Error("Missing or duplicate case ID");ids.add(c.id);let p=precise(c);if(p.reason)excluded[p.reason]=(excluded[p.reason]||0)+1;else eligible.push({c,...p});for(const k of Object.keys(groups)){for(const tag of tags(c,k)){if(!groups[k].has(tag))groups[k].set(tag,[]);groups[k].get(tag).push(c.id);}}}
 for(let i=0;i<eligible.length;i++)for(let j=i+1;j<eligible.length;j++){let a=eligible[i],b=eligible[j];let gap=Math.max(0,a.start-b.end,b.start-a.end)/3600000,d=distance(a.p,b.p),upper=d+a.uncertainty+b.uncertainty;if(gap>hours||upper>km)continue;let related=(a.c.relatedCaseIds||[]).includes(b.c.id)||(b.c.relatedCaseIds||[]).includes(a.c.id);pairs.push({ids:[a.c.id,b.c.id],gapHours:gap,centerDistanceKm:d,upperDistanceKm:upper,related,independence:"not established"});}
 const themes=Object.fromEntries(Object.entries(groups).map(([k,m])=>[k,[...m.entries()].filter(([,v])=>v.length>=2).map(([tag,ids])=>({tag,ids:ids.sort()})).sort((a,b)=>b.ids.length-a.ids.length||a.tag.localeCompare(b.tag))]));
 return {total:cases.length,eligible:eligible.length,eligibleIds:eligible.map(x=>x.c.id),excluded,pairs,themes,parameters:{hours,km},warning:"Screening only. Shared tags and spatial-temporal proximity do not prove a common object, independence, or anomaly. Registry counts are not population rates."};
}
export { analyzeAtlas };
