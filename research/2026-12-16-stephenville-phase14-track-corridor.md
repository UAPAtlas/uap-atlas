# Phase 14 — Dublin track corridor and coded-traffic reference test
16 Dec 2026. Input verified regional extract SHA256 f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a from Phase 12/13 artifact. Python analysis executed locally on 31,482-row two-site regional extract. Production Phase 11 deployment run 49890779550 succeeded; PR4 remains draft, now mergeable against main. No changes to admitted case registry.

## Conditional inter-site agreement reference
00:50–01:45 UTC, Jan 9 2008. For each FTW Bcn/Reinf plot find bracketing QYS Bcn/Reinf plots with same non-generic Mode 3 code (exclude 1200,0000,7000,7700,7600,7500), each within 15s, Mode C within 300 ft, interpolated segment <=750 mph, residual <=5km. Local tangent approximation: x=111.195*cos(32deg)*(lon+98.4), y=111.195*(lat-32) km. Interpolate to FTW time. This is a conditional reference for selected coded traffic, NOT independent truth or formal calibration; selection truncates residual distribution; repeated samples and shared codes not independent aircraft. Broad: 1721 comparisons, 34 codes, median 0.300650 km, p90 0.471568 km, p95 0.545009 km; median FTW-minus-QYS offset +0.025942 km east, -0.255865 km north. Original Phase 13 geographic box: 38 comparisons, 5 codes, median 0.290952 km, p90 0.456100 km, p95 0.558307 km. Do not apply this as calibrated uncertainty to primary-only detections.

## Frozen six-plot model and additional candidate detections
Phase 13 anchors FTW lines 40761,42223,46286; QYS 45068,46451,51616, all site_09Jan2008_0100.txt. OLS x,y versus seconds after 01:20 UTC: intercept (-1.65008621,0.88105167) km; slopes (0.02148773,-0.01119043) km/s. Anchor fit 54.1943 mph, bearing117.5097°, RMS0.386017km. Test all 225 Sch plots in retained broad region 01:20–01:35 UTC. No new track linkage inferred automatically.
Threshold km | All plots | Additional non-anchor
0.5 | 8 | 4
1 | 11 | 5
2 | 13 | 7
11-plot exploratory refit (same selected rows, not holdout validation) 52.60275 mph, bearing121.40227°, RMS0.358114km; 4 FTW,7 QYS. Extent 01:20:47.800–01:26:28.540 UTC (340.740s), largest gap 118.285s. No continuation of fixed straight-line corridor identified within 2km after 01:26:28.540 through 01:35. Not evidence of disappearance; alternative paths or missed detection remain possible. Full additional candidate list, all in 0100 files:
site | line | time UTC | residual km
QYS |40903|01:20:37.670|1.498
QYS |41247|01:20:47.800|0.209
QYS |42288|01:21:18.125|1.404
QYS |43338|01:21:48.460|0.432
QYS |45413|01:22:49.225|0.149
QYS |47143|01:23:39.680|0.235
FTW |47689|01:26:28.540|0.759
All 13 plots lack a Bcn/Reinf plot within ±20s and 3km in retained FTW/QYS extract. This is NOT elimination of aircraft, other sensors, clutter, propagation or alternative track associations.

## Descriptive shifted-corridor controls
Shift frozen model AND its 15-minute time window relative to all Sch plots. Offsets seconds -1200,-900,-600,-300,-120,-60,0,+60,+120,+300,+600,+900,+1200. Total Sch plots respectively 394,343,325,287,254,233,225,213,203,187,205,263,319. At 0.5 and 1km all nonzero offsets have 0 matches; zero offset 8 and 11 (incl six anchors, 4 and 5 additional). At 2km counts 0,0,0,0,0,13,13,10,0,0,0,0,0. Thus ±60s broad-corridor counts are comparable; offsets reuse much of same data, not independent replicates. Outcome-informed model/window and thresholds prevent formal significance claim. Candidate path roughly east-southeast at ordinary ground speed, unknown altitude and identity. No 187-return sequence reconstruction yet. Next: reproduce longer sequence with explicit track-selection rules and alternative associations; blind controls using whole archive, if possible.

## Reproduction
Use verified Phase 13 ZIP with the regional CSV.gz, script scripts/stephenville-track-corridor.py; local exact script and full results supplied in Phase 14 package. No outside archive contact. No extraordinary performance established.
