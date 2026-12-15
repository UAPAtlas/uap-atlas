import assert from 'node:assert/strict';
import { analyzeAtlas } from '../correlation-intelligence.mjs';
const synthetic = (id,lon=0,patch={})=>({id,temporal:{eventForm:"single-event",precision:"minute",startDateTime:"2020-01-01T00:00:00Z",endDateTime:"2020-01-01T00:05:00Z"},geospatial:{role:"event-location",geometry:{type:"Point",coordinates:[lon,0]},uncertaintyKm:1},phenomena:{shapes:["Sphere","sphere"]},...patch});
const result = analyzeAtlas({cases:[synthetic("a"),synthetic("b",.1,{relatedCaseIds:["a"]}),synthetic("c",.1,{geospatial:{role:"representative-centroid",geometry:{type:"Point",coordinates:[.1,0]},uncertaintyKm:1}}),synthetic("d",.1,{temporal:{precision:"month",eventForm:"single-event"}}),synthetic("e",2)]});
assert.equal(result.eligible,3); assert.equal(result.pairs.length,1); assert.equal(result.pairs[0].related,true); assert.equal(result.pairs[0].independence,"not established"); assert.equal(result.themes.shapes[0].ids.length,5);
assert.throws(()=>analyzeAtlas({cases:[synthetic("a"),synthetic("a")]}), /duplicate/);
console.log("Correlation screening fixtures passed");
