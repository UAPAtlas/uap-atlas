# Correlation Intelligence — first research pass (2026-12-15)

This experiment reads the existing Atlas schema without modifying case records. It does not infer a shared phenomenon or assign anomaly probabilities.

- Registry dossiers: 163
- Strictly eligible for proximity screen: 1
- Candidate pairs at 1 hour / 100 km upper-bound distance: 0
- Exclusion reasons (first applicable): time precision or conflict: 121; not a bounded single event: 35; missing or approximate event point: 3; missing or broad timestamp interval: 3.
- Eligible case IDs: BF-1957-RA-01.

Exact normalized morphology tags: sphere (21), light (18), disc (15), formation (8), triangle (7), cross (6), oval (5), rocket (4). These counts describe a curated registry, not population prevalence. They include resolved/disputed cases and potentially related reports.

## Next evidence intake

The current registry has a 2026 ridge-line triangle dossier (BF-2026-TR-01). Its own admission review establishes that FBI D043 and AARO D176 overlap; their time and duration conflict and measured speed is absent. Preserve one event and do not treat agency count as witness independence.

The registry search did not locate W-72 / W72 or FAA-UAP-D001–D004 references. Review Release 09 Navy D268, D270, D272 and FAA D001–D004 as potential intake, with original document pages, distinct event IDs, source dependence, conventional alternatives and explicit missing footage. No new dossiers are admitted here. Reconcile with Gimbal, GoFast and the existing 2015 Atlantic series first. No external or private archive links have been added.

## Usage

Serve the repo over HTTP and open correlation-intelligence.html. It reads atlas-data.json and links back to existing case IDs. Run node scripts/test-correlation-intelligence.mjs. This is a standalone experimental page; no navigation or generated asset changes. A real browser regression and full project QA are required before publication.
