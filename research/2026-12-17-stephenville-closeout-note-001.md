# Honey Dew research note 001 — Independent computational reanalysis of the January 8, 2008 Stephenville radar observations
17 December 2026 | Preliminary research report; not peer reviewed.

## Abstract
We reprocessed the complete 40-file publicly deposited FAA archive (Zenodo DOI 10.5281/zenodo.10530422), verifying published MD5 hashes and recording SHA256. The archive contains 1,726,268 exported messages, including 270,457 Sch primary radar messages. These totals do not count objects. A published isolated high-speed displacement calculation was reproduced, but target association remains unsupported. A graph-constrained long-duration candidate and a smaller two-station candidate were recovered by an unguided regional search. Comparable persistent radar sequences occur elsewhere in the data. Historical weather comparisons support passive motion as a plausible alternative for several sequences. No result establishes extraordinary performance, target identity, or nonhuman origin.

## Methods and findings
| Investigation | Result | Boundary |
|---|---|---|
| Archive acquisition | 40/40 files; 1,726,268 rows, zero reported parse errors | Deposited data, not proof of complete original FAA holdings |
| Selden | 2,098.1 mph between two primary plots, 20.405 seconds | Conditional displacement only |
| Graph-guided long track | 190 selected returns, 43.9 mph net displacement, 414.26s gap | Approximate reproduction of 187; original selection unavailable |
| Dublin | 11 initial selected plots, 52.6 mph fit; broader unguided candidate 51 plots, 53.6 mph | Two-station conditional association; no altitude |
| Coded traffic agreement | 1,721 selected inter-site comparisons, median 0.301km | Not a formal radar calibration |
| Unguided search | 160/190 prior rows recovered by strongest FTW candidate; 11/11 Dublin rows by pooled candidate | Retrospective region/speed band; not blinded |
| Earlier comparator | 269 plots, 18.5 mph, 52m16s | More persistent than reported candidates; no witness linkage |
| Shuffled controls | Max occupied 30s bins actual 91/82/98 vs shuffled maxima 39/30/51 | Ordinary moving targets also destroyed by shuffling; no p-value |
| Wind comparison | Nearest 00Z KFWD level residuals 2.83, 2.91, 1.54, 6.47 m/s (earlier pooled, earlier Rogers, long FTW, Dublin) | Best-level postselection; station separated geographically; unknown altitude |
| NEXRAD | Six of 75 indexed volumes sampled; no robust reflectivity association | Exploratory decoder not independently validated; no detection exclusion |

The original 2008 and revised 2010 reports disagree materially about winds aloft. Retrieved Fort Worth sounding data supports NW winds at some levels. The long-duration sequence has a close wind-vector match (1.54 m/s at 4267m MSL), not a demonstrated target altitude. Dublin has weaker agreement (6.47 m/s), not proof against passive motion. The published 532 mph excursion was not reproduced by the graph-guided selection (maximum adjacent-pair conditional 385.84 mph). All four major fitted slow candidates head SE/ESE; 18 of 32 pooled hypotheses in southeast quadrant. Hypotheses overlap; no formal directional significance test.

## Provenance and reproducibility
Primary archive: https://doi.org/10.5281/zenodo.10530422. Phase 12 run https://github.com/UAPAtlas/uap-atlas/actions/runs/49880342446 (artifact 17036904285), regional extract SHA256 f7f5781e4b55254a6c92c63f4cfcdeb26da3787dc7ef2aa22d6091baef6bf66a. Weather radar run 50138515303 (artifact 17154988112), sounding run 50139130316 (artifact 17156086009). Individual research reports and executable scripts in repository. Phase15–17 local package scripts/data are not all stored in GitHub; workflow artifacts have finite retention. See phase reports for source identifiers and limitations. This preliminary synthesis is not a completed reproducibility publication until remaining code and outputs are permanently archived and independently checked.

## Disposition
Deprioritize further Stephenville analysis after phase 17.2. Preserve unresolved questions: exact original 187 selection; physical associations, local atmospheric reanalysis, full weather radar comparison and wider held-out controls. Reopen if new source evidence, independent replication, calibrated target altitude or stronger multi-sensor association becomes available. Do not treat an unresolved observation as evidence of extraordinary technology or concealment. No outside archive inquiries. Original Atlas case registry unchanged.
