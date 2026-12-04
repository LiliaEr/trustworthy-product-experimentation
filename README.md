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
.venv/bin/python -m pytest -q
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
