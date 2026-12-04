# Cookie Cats data

Download source: [Cookie Cats on Kaggle](https://www.kaggle.com/datasets/arpitdw/cokie-cats), uploaded by Arpit Dwivedi (`arpitdw`), version 1. The project author confirmed this download location. The local CSV has not been byte-compared with a fresh Kaggle download.

Kaggle's public metadata reports **license: Unknown** (checked 4 December 2026). Attribution does not establish redistribution permission. No dataset license is inferred from licenses of associated notebooks. See [retained source metadata](source_metadata.json).

The unchanged local [cookie_cats.csv](../cookie_cats.csv) contains 90,189 player records. Its SHA-256 is recorded in [analysis parameters](../reports/phase1_results.json).

| Field | Analysis interpretation |
|---|---|
| `userid` | Player identifier; one row per player |
| `version` | Supplied group label: `gate_30` or `gate_40` |
| `sum_gamerounds` | Recorded total rounds per player; not the level reached |
| `retention_1` | Supplied binary D1 retention flag |
| `retention_7` | Supplied binary D7 retention flag |

The retrieved dataset metadata contains no description specifying observation windows. This file has no installation dates, extraction date, assignment logs or exposure events. Exact retention definitions, complete follow-up and assignment completeness cannot be verified. No observation-window length is inferred from other copies of Cookie Cats.

All rows remain in the main analysis. Tail exclusions and pooled-p99 capping are separate diagnostics. Derived tables are in `reports/`.
