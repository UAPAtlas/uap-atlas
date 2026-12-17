# Phase 17.2 — Historical weather recovery and comparison
17 Dec 2026. No outside archive inquiries; no production changes. Source FAA candidate CSV from Phase17 package (269/172/161/51 rows). Two new acquisition scripts/workflows committed on laboratory branch.
## Acquired data
Workflow 50138515303, artifact 17154988112: ZIP SHA256 121fb9bcbcae45d5ee6b2661e912f8c0d0094d40284e7b711382483e3ff3d5f0. Three public NEXRAD site inventories, 25 volume keys each in 22:00 Jan8–02:00 Jan9 UTC, 75 total. Six representative gzip volumes downloaded; bytes match archive listed sizes and single-part ETag MD5; SHA256 in summary. All six independently reopened, decompressed to 6,427,800 bytes each; 24-byte AR2V volume header with exact station and nominal UTC, 2643 fixed-length 2432-byte records, 2520 legacy type1 radials (360 each in seven cuts, VCP32, reflectivity in cuts1/3/5/6/7). Samples: KFWS 22:29:04 and 01:22:16; KDYX 22:33:13 and 01:27:05; KGRK 22:31:23 and 01:25:48. Not full temporal coverage. IGRA station archive downloads exceeded configured 80MB cap, no IGRA results.
Workflow 50139130316, artifact 17156086009: ZIP SHA256 94d13332b5cd4841c535b091f6fdbaca054402a56a7eeccef2c52a22d7695063. IEM date-specific JSON 8 profiles (KFWD 3, KMAF 2, KDRT 3), UWYO station72249 3 HTML profiles; all requested times/stations verified and bytes matched manifest SHA256. One missing KMAF Jan8 12Z response. Both Fort Worth archives can share same radiosonde source; not independent measurements. Profile nearest event: Jan9 00Z (=Jan8 18 CST). Other dates Jan8 12Z, Jan9 12Z. IEM JSON wind speed knots; UWYO displayed m/s. Source IEM https://mesonet.agron.iastate.edu/json/raob.py?help= ; UWYO https://weather.uwyo.edu/upperair/sounding.shtml ; NOAA station list https://www.ncei.noaa.gov/pub/data/igra/igra2-station-list.txt (Stephenville 72260 record ended 1994).
## Wind-vector comparison
Compare required passive velocity vectors to reported archive levels 0–15km MSL, using east/north components with wind FROM reversed. Nearest reported level, no extra interpolation; Wyoming tabulation can contain interpolated levels. No claim of known altitude. IEM KFWD Jan9 00Z (34 usable levels):
|Candidate|Radar mph/bearing toward|Best level m MSL|Wind from deg|Wind mph|Residual m/s|
|---|---|---:|---:|---:|---:|
|Earlier pooled|18.53/134.75|2743|295|18.4|2.83|
|Earlier Rogers|37.98/118.41|4267|305|42.6|2.91|
|Long FTW|43.66/120.66|4267|305|42.6|1.54|
|Dublin|53.56/138.64|3657|320|39.1|6.47|
UWYO same nominal profile (72 levels): residuals 2.83,2.04,1.55,6.46 m/s respectively. IEM Del Rio at 00Z earlier pooled residual1.22m/s at1828m, wind310deg/20.7mph; spatially remote, not local confirmation. Midland/Del Rio other times and 12Z Fort Worth preserved in full comparison JSON. Main finding: long-sequence motion compatible with reported winds at one plausible height, Dublin poorest match in nearest Fort Worth profile; no inferred target altitude/identity and no exclusion of wind at other positions/times. Earlier report discrepancy cannot be settled by one regional sounding alone. 
## NEXRAD geometry and first reflectivity screen
Median ranges km (KFWS/KDYX/KGRK): earlier pooled91.65/137.56/148.94; earlier Rogers117.04/162.80/113.25; long104.67/144.79/134.87; Dublin118.49/119.25/153.25. Standard-refraction 4/3 earth radius nominal0.5deg KFWS beam centers1.27–1.93km above antenna; not FAA altitude. Exploratory local MSG1 decoder using published format offsets, legacy reflectivity (raw>=2, dBZ=(raw-66)/2), per-ray collection timestamp; ground arc approximated with 4/3 effective earth radius; inspect all reflectivity cuts within 3km and +/-120s of each selected FAA plot. No independent PyART validation yet. Counts below are plot/volume opportunities, repeated across radar sites; not independent detections. Valid reflectivity code does not imply same target.
|Sample|Candidate|FAA plots with sampled gates|Plots with >=1 valid echo gate|max dBZ|
|---|---|---:|---:|---:|
|KFWS 22:29|Earlier pooled|77|0|none|
|KDYX 22:33|Earlier pooled|83|0|none|
|KGRK 22:31|Earlier pooled|83|0|none|
|KFWS 22:29|Earlier Rogers|57|7|-2|
|KDYX 22:33|Earlier Rogers|55|0|none|
|KGRK 22:31|Earlier Rogers|59|5|3|
|KFWS 01:22|Long|51|0|none|
|KDYX 01:27|Long|43|0|none|
|KGRK 01:25|Long|45|0|none|
|KFWS 01:22|Dublin|21|0|none|
|KDYX 01:27|Dublin|23|0|none|
|KGRK 01:25|Dublin|21|0|none|
Six samples only; no robust reflectivity association found, weak echoes in earlier Rogers neighborhoods not assigned to FAA target. Missing echoes cannot exclude precipitation, birds, insects, balloons, aircraft, radar artifacts or non-detectable targets: different wavelength, sensitivity, beam height, altitude unknown, temporal sample sparse. Doppler velocity and full sequence not evaluated. Source NOAA Level II DOI10.7289/V5W9574V; message layout reference ARM Py-ART https://github.com/ARM-DOE/pyart/blob/main/pyart/io/nexrad_level2.py .
## Next
Verify decoder against established software, retrieve all 75 indexed volumes, compare reflectivity and radial velocity with spatial/time-matched off-track controls; obtain local hourly pressure-level reanalysis to test wind vectors along path, not a single sounding; include meteorological/ordinary traffic control candidates. Keep Selden isolated pair separate. No extraordinary technology or object identity established. Full local package includes both acquisition ZIPs, selected FAA candidate rows, geometry JSON, executable screening/comparison scripts and JSON results. No case registry or live Atlas changes.
