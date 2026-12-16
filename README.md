# Intermediate portfolio checkpoint — 16 December 2026

SQL29–30 recorded-open activation is **COMPLETE within documented scope**. On the common 3,921-ID population, activation is 82.35% within 24h and 84.06% within 7d: 67 additional recorded activations, +1.709pp. Earlier gameplay and unknown capture constrain acquisition meaning; recorded nonprogression is not confirmed abandonment. See [F60–F65](reports/phase2_product_analytics_report.md), [methodology and lessons](notes/research_methodology_and_lessons_learned.md), [checkpoint/privacy/reproducibility](notes/phase2_intermediate_publication.md).

SQL31 Normal same-level sequence analysis is **prepared/tested, COST-BLOCKED and NOT ANALYTICALLY EXECUTED**. Both estimates are 1,130,801,168 bytes, above the unchanged 1 GiB cap; one bounded optimization saved 0%. Full exact SQL28 pipeline remains BLOCKED/NOT VERIFIED; engineering qualification/large stress work is DEFERRED. Flood-It Power BI and final English localization remain future work. The historical README below is retained; this dated status supersedes its earlier current-status paragraph.

Offline aggregate reproduction (no BigQuery/ADC/network):

```sh
python scripts/validate_public_activation.py
```

Synthetic/regression tests use the existing dependencies and generated fixtures. Set `FLOODIT_PROJECT_ID=public-test-project`, leave private validation unset, and follow the public test instructions below. No analytical execution is authorized by this publication; all real queries require separate approval, fresh matching Dry Run and the 1GiB cap. Private receipts and exact extreme-observation delays are intentionally unavailable. Existing English content is preserved; this is an intermediate release, not full localization.

---

> Phase 1 analytical content below is retained from the public base, including its historical roadmap; its test command now explicitly selects Phase 1 tests. The following Phase 2 status supersedes the older Flood-It “planned, without results” sentence.

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

Phase 2: [product analysis and F01–F59](reports/phase2_product_analytics_report.md), [public validation and availability](notes/phase2_public_validation_summary.md), [artifact manifest](notes/phase2_artifact_manifest.public.json), [published CSVs](data/processed/phase2/README.md), [BigQuery configuration and execution controls](notes/phase2_bigquery.md).

Phase 2 dependencies: `requirements-phase2.txt`. Execution requires your explicit project configuration, mandatory matching dry run, separate explicit authorization and a maximum 1 GiB per query. No query is authorized by reading this portfolio. Public synthetic tests use generated evidence files with real checksums; private historical validation is a separate explicit opt-in group. See the public validation summary for scope and remaining limitations.

## Public tests and private evidence

In an environment with the existing Phase 1 and Phase 2 dependencies (including pytest, DuckDB and psutil), run all public Python tests with a synthetic project setting; ADC and BigQuery clients in these tests are mocked:

```bash
FLOODIT_PROJECT_ID=public-test-project PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  .venv/bin/python -B -m pytest -q -rs -p no:cacheprovider tests
```

Leave `FLOODIT_PRIVATE_VALIDATION` unset for this public command. Tests generate synthetic CSV/registry/Parquet fixtures only in temporary directories. The completed offline run recorded **210 PASS, 0 FAIL, 1 SKIP, 0 deselected**, plus **38 passing subtests**. The skip is the historical private-evidence test, whose result remains **NOT VERIFIED**; it is not a public pass. This does not establish full public analytical end-to-end reproducibility or fresh-environment installation reproducibility. No dependency installation was performed for this validation.

Private validation is explicitly requested with:

```bash
FLOODIT_PRIVATE_VALIDATION=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  .venv/bin/python -B -m pytest -q -p no:cacheprovider \
  tests/test_phase2_board_screen_sharded.py::PrivateEvidenceTests
```

This private command **fails** when the required private registry is absent or invalid; it never substitutes a summary, dummy checksum or a successful skip. The private evidence is intentionally excluded from this repository. Do not copy it into the public clone. Full private pipeline validation remains outside the public test result.

---

# Trustworthy Product Experimentation

A reproducible Cookie Cats experiment review: effect estimation, assignment diagnostics and a product decision under incomplete evidence.

## Should the first gate move from level 30 to 40?

**Recommendation: do not roll out gate 40 on this evidence.** Observed D7 retention is 19.02% in gate 30 and 18.20% in gate 40: **−0.820 percentage points**, or −4.31% relative to control. The 95% player bootstrap interval is **[−1.334, −0.317] pp**. The unadjusted permutation p-value is approximately 0.00136.

These are conditional estimates, not a validated causal conclusion. Group sizes are 44,700 and 45,489; against an assumed 50/50 allocation, Pearson's SRM p-value is 0.008608. The actual allocation plan, assignment logs and complete D7 follow-up cannot be verified from this export. SRM flags an investigation; it does not itself prove bias.

![Retention differences and marginal 95% bootstrap intervals](figures/phase1_retention_effects.png)

The mean-rounds difference is sensitive to one control player with 49,854 rounds: removing this observation changes the difference from −1.157 to −0.043 rounds per player. The main analysis keeps every record; exclusion and pooled-p99 capping are separate diagnostics.

## Read the case

- [Reconstructed analysis plan and future-test decision rules — English](reports/analysis_plan.md): metric roles, proposed harm margins, validity hold, multiplicity and sample-size scenarios.
- [Executed notebook — Russian](notebooks/01_cookie_cats_design_and_audit.ipynb): data loading, DuckDB audit, estimates, figures and sensitivity analysis.
- [Product decision memo — Russian](reports/phase1_decision.md).
- [Data source, definitions and limitations — English](data/README.md).

The design is reconstructed after seeing the data, not preregistered. D7 is the retrospectively selected primary endpoint. BH q-values across D1, D7 and rounds describe a separate exploratory family; they do not repair retrospective selection. D1 and rounds have not established guardrail safety. Proposed thresholds in the plan are illustrative assumptions requiring product approval.

## Reproduce

Tested in the existing Python 3.14 environment. From the repository root:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -q tests/test_statistics.py tests/test_edge_cases.py tests/test_dashboard_data.py
.venv/bin/python scripts/run_notebook.py
```

The runner executes and saves the notebook, updating CSV/JSON results in `reports/` and PNG figures in `figures/`. Statistical helpers live in `src/`; file-quality checks live in `sql/`. The source CSV is unchanged and its SHA-256 is retained in `reports/phase1_results.json`. `requirements-lock.txt` records the tested Python 3.14/macOS dependency versions; the commands above install the compatible ranges in `requirements.txt`.

## Source and attribution

Data downloaded from [Cookie Cats on Kaggle](https://www.kaggle.com/datasets/arpitdw/cokie-cats), uploaded by Arpit Dwivedi (`arpitdw`), version 1. The project author confirmed the download location; it has not been byte-compared with a fresh download. Kaggle metadata lists the dataset license as **Unknown**, checked 4 December 2026. Dataset redistribution permission remains unverified. See [retained metadata](data/source_metadata.json).

## Optional interactive view

[Download dashboard.html](dashboard.html) and open it locally. GitHub displays HTML source rather than running the app. For an HTTP preview, run:

```bash
.venv/bin/python -m http.server 4173 --bind 127.0.0.1 --directory dashboards/dist
```

Then visit `http://127.0.0.1:4173/`. The dashboard is a supporting view; the notebook and analysis plan contain the full argument. [Build instructions](dashboards/README.md). Power BI import instructions are available, but a `.pbix` file has not been created.

## Scope and next work

Cookie Cats is the implemented case. Flood-It cohort analysis, statistical simulations and Hillstrom causal analysis are planned, without results: [roadmap](reports/roadmap.md). [Validation record](reports/validation.md) and [AI usage disclosure](AI_USAGE.md).
