# UAP Atlas V2 — research workspace
Separate entrypoint: `v2/index.html`. Serve the repository over HTTP; use `/v2/`. The original root Atlas is unchanged, including all original case links, map, assets and Blackfile mode. V2 reads the shared data and does not rewrite the registry.

Sections: overview, embedded Global Atlas, searchable case registry with source boundaries, embedded Correlation Intelligence, Blackfile seven-question analysis and an evidence acquisition queue. Proposed leads are not new case admissions. No external data imported.

Run `node scripts/test-correlation-intelligence.mjs` and `node scripts/test-v2-workspace.mjs`. Browser and full CI verification remain required. GitHub Pages publishes from main only; a branch is not a deployed site. After review and merge, intended public path is https://uapatlas.github.io/uap-atlas/v2/. The original root remains V1.

V2.1 adds an exact feature explorer, interval-based broad proximity screen, interactive case network, contradiction ledger and seven W-72 intake summaries. Run `node scripts/test-v2-intelligence.mjs` in addition to the V2 and strict-screen tests. Source-reference links do not prove shared identity or independence; intake is not case admission.
