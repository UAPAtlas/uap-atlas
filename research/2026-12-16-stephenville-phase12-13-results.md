# Stephenville Phase 12–13: full archive and FTW/QYS proximity screen
16 Dec 2026. Full ingest workflow 49880342446, artifact 17036904285; ZIP SHA256 e2db868c98e8222173b0e8c5a902b51a13b2fd4afe2b60c84beb00042f51c24c. Independently reopened artifact, verified subset SHA256 f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a. All 40 files matched archive size and MD5, distinct SHA256 recorded, 1,726,268 rows and parsed message counts reconcile. FTW 477229, QAZ 326110, QOO 226219, QYS 511709, RSG 185001. Sch 270457. QOO has no Sch; not equivalent sensor availability. No parser errors reported; 1629 rows outside nominal half-hour files. Actual overall timestamps 22:00:01.065Z through 02:00:01.730Z; test uses [22:00,02:00) UTC and exact plot-row deduplication (zero duplicates in original extract). Earlier 2.8M figure not reproduced; cannot assume cause. Regional extract 31482 rows, including FTW Sch4791/QYS Sch2213.
## Fixed retrospective screen
As specified in Phase 11: Sch only, 31.85–32.10 N / −98.5–−98.2 E (longitude degrees west), 01:15–01:35 UTC Jan 9 (=19:15–19:35 CST Jan 8); 18 FTW and 30 QYS plots (540 possible pairs). Match absolute time separation and haversine distance; no calibration/altitude corrections. Full ROI 219 FTW /170 QYS Sch rows. For controls select QYS window shifted by ±60,120,300,600,1200s, subtract shift from timestamps; compare to fixed FTW window. Different counts, traffic and time-dependent clutter; descriptive only, not p-values.
| Time tolerance | 0.5 km | 1 km | 2 km |
|---|---:|---:|---:|
| 5 s |0|3|6|
|10 s|0|3|8|
|20 s|0|5|10|
10 pairs at broad threshold = 8 unique plots at each sensor, not 10 separate objects. Control counts at 20s/2km: offsets -1200,-600,-300,-120,-60,+60,+120,+300,+600,+1200 -> 0,0,0,0,1,3,0,0,0,0. Actual QYS denominator counts respectively 8,13,18,25,25,33,30,32,24,17. No significance claim.
## Exploratory follow-up
Seven pairs at 01:16–01:17Z cluster near beacon/reinforced plots bearing Mode 3 code 5214 and Mode C ~17,200–17,300 ft (within ±20s and 3 km of FTW plot, both sites). This is a plausible ordinary-aircraft/formation association, not proof of identity. Three later pairs during reported Dublin interval have no Bcn/Reinf within that same neighborhood. They are:
| FTW UTC | FTW line | QYS UTC | QYS line | Δt s | distance km |
|---|---:|---|---:|---:|---:|
|01:22:26.045|40761|01:22:39.125|45068|13.08|0.6912|
|01:23:16.665|42223|01:23:19.535|46451|2.87|0.7417|
|01:25:37.965|46286|01:25:51.115|51616|13.15|0.5520|
All source files FTW/QYS_09Jan2008_0100.txt. Corresponding FTW lat/lon (31.9958675,-98.3792016667), (31.9883994444,-98.3705838889), (31.9722913889,-98.3409975). QYS (31.9911894444,-98.3840275), (31.9850483333,-98.3773833333), (31.9748127778,-98.3359569444). Fit ordinary least squares linear position vs UTC seconds to six selected plots, local tangent approximation x=111.195*cos(32°)*(lon+98.4), y=111.195*(lat-32). Combined conditional speed 54.1943 mph, bearing117.51°, residual RMS0.386km. FTW 52.036 mph /125.32° /0.089km; QYS57.718 mph /110.28° /0.198km. This is a selected sparse sequence, not a confirmed trajectory; no altitude, calibrated uncertainty, independent object identity, or association with specific visual report. Does not reproduce exactly the original 47 mph estimate. No extreme speed supported by this six-plot fit. Next: examine all intervening plots, sensor registration using coded aircraft, blind comparison of plausible alternatives and broader false-association controls. No external archive contact. No change to admitted case registry.
