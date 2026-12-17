# Phase 15 — Graph-constrained reanalysis of the 187-return sequence
17 Dec 2026. Schulze–Powell revised report (2010), pp. 40–42, Graph 4-4. Public source: https://noufors.com/Documents/Books%2C%20Manuals%20and%20Published%20Papers/Pilot%20Reports%20of%20UFOs/Dublin%20Stephenville%20Radar%20Report%20prime%202.pdf . Visually inspected graph p42 and text p41. Authors report 187 FTW returns, 40–50 mph, a 7:03–7:10pm gap and uncertain 532 mph excursion at 7:32pm. Original exact row list not recovered.

## Input and method
Executed Python locally against verified regional CSV.gz SHA256 f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a (Phase 12 artifact 17036904285). FTW/QYS primary Sch only. 00:51–02:00 UTC Jan 9, 2008 = 6:51–8:00pm CST Jan 8. 1147 FTW and 519 QYS Sch records in retained region/window. Approximate manual read-off from graph, using rounded annotations as temporal knots: (seconds since 00:51Z, lon, lat) (0,-98.422,32.029),(720,-98.279,31.976),(1140,-98.193,31.938),(2460,-97.94,31.815),(4140,-97.67,31.676). Piecewise linear interpolation in time, local km scales longitude 94.3 and latitude 111.2. Select all points within 2 km of interpolated position. No RL or beacon exclusion, no count forced, no claim that these were the authors' exact 187. Region bounds 31.5–32.6 N, −99–−97.5 longitude.

## Results
Tolerance km | FTW count | QYS count
0.25 |27|0
0.5|89|0
1|153|0
2|190|0
3|191|0
5|193|0

190 selected returns. First FTW_09Jan2008_0030.txt line38803 00:51:05.820Z (32.0267116667,-98.4234238889); last FTW_09Jan2008_0130.txt line47526 01:59:59.200Z (31.6746547222,-97.6703519444). Span 4133.38s, net displacement 81.090743km, conditional average 43.88535 statute mph. Largest gap 414.26s from 01:03:23.670 to 01:10:17.930 UTC. This reproduces the approximate published gap, not proof of disappearance. No QYS Sch within 5km of the time-position model; no QYS Sch within 2km and 20s of any selected FTW plot in extract. No calibrated coverage/altitude model. Four selected FTW plots have Bcn/Reinf within 3km/20s (seven neighbor rows, codes 7415,1340,2677). Not eliminated as ordinary aircraft. This sequence is distinct from the earlier Phase 14 two-station Dublin candidate; don't conflate them.

Maximum adjacent-pair displacement speed 385.8428 mph at 01:31:51.550Z, 10.110s from previous selected plot, file FTW_09Jan2008_0130.txt line3017. 532mph figure not reproduced in this selection; differing point selection and uncertainty may matter. No physical acceleration confirmed. 

## Sensitivity and controls
Endpoint-only linear time interpolation, no interior knots: counts at 0.5/1/2/3/5km = 15/41/102/191/193. Graph-informed time knots materially affect narrow corridor selection. Earlier-time controls shift entire 69-minute template; all remain within archive. Offsets -3600,-1800,-900,-600,-300,-120,-60,0s: all FTW Sch denominators 2021,1854,1378,1325,1228,1181,1166,1147; counts within 1km 0,0,1,0,1,1,36,153; within 2km 0,0,2,1,1,32,139,190. Overlapping, outcome-informed controls not p-values, no statistical significance claimed. Do not infer physical target identity, nonhuman origin, unusual propulsion, size or altitude.

## Next
Phase 16: blind track-finding on all regional primary plots, compare similarly persistent ordinary and uncoded tracks, matched control windows, preserve search space and multiple-testing adjustment. Verify whole-archive coverage for additional stations and weather when feasible. The local Phase 15 research package contains executable code, complete JSON and exact selected row CSV with source identifiers and original verified regional extract. No outside inquiries. No production changes.
