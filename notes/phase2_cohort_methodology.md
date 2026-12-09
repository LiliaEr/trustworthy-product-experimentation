# Phase 2.6 — Cohort anchor methodology

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Steps1–6 completed 2026-12-08; **Phase2.6 Completed for local technical validation and documentation; interpretation Requires Validation**. C reported remains baseline. [Step6 final validation](phase2_cohort_retention_validation.md) governs current acceptance, test coverage and the consolidated Power BI contract. Earlier sections retain historical checkpoint scope.

## Scope and controlling definitions

Source: `firebase-public-project.analytics_153293282.events_*`, constant `_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'`. Observation window: **2018-06-12–2018-10-03 inclusive**, 114 reported calendar days. Inputs reviewed: SQL/CSV09,10,12,15,16 and relevant Phase2 documentation only; no Phase1 reread. Infrastructure read: `src/floodit_bigquery.py` and [BigQuery controls](phase2_bigquery.md). Definition authority: [metric definitions](phase2_metric_definitions.md), [activity definitions](phase2_activity_definitions.md), [quality report](phase2_data_quality_report.md).

Grain internally is one exact non-NULL, nonblank `user_pseudo_id`; TRIM is only an exclusion test, not normalization/merging. Total universe: **15,175 IDs** over **5,700,000 rows**. No event-type allowlist, timestamp filter on the entire universe, parameter UNNEST or deduplication is applied. Counts describe pseudonymous IDs, not people. No anchor is a confirmed installation date.

## Definitions, eligibility and time basis

- **A — First Open:** reported event_date of the earliest observed first_open by valid absolute timestamp. Timestamp validity means positive microseconds and successful SAFE.TIMESTAMP_MICROS. Among equal earliest timestamps choose the minimum valid reported date (NULL last); identical rows are interchangeable for this anchor. If all dates at that timestamp are invalid, A is missing; a later first_open is not substituted. Diagnostics separately count repeated emissions, earliest-timestamp ties and distinct tied reported dates, including NULL as a distinct ambiguity value. In this snapshot there are no ties, so SQL12's nondeterministic tie rule has no numerical effect.
- **B — First Touch:** UTC DATE of the earliest valid user_first_touch_timestamp across observed rows for the ID. Positive and representable is syntactic validity, not proof of semantic correctness. Missing valid values => missing anchor; multiple distinct valid values => consistency flag, using minimum as a declared deterministic policy. Here all IDs have exactly one distinct valid value, so the conflict policy is inactive. UTC is not presumed to be the reported timezone.
- **C — First Observed Activity:** minimum valid reported event_date over **all recorded event types** in the full available sample; no valid event timestamp is required. This is the O-based New Observed Users contract from SQL15, not first E/G activity. SQL22 adds an exact eight-digit format guard before SAFE.PARSE_DATE; CSV09 confirms no malformed source date, and all 114 C cohorts match CSV15 exactly.

A/C use the reported calendar, whose timezone is unknown. B uses UTC. Positive, safely convertible but implausibly old first-touch values remain included and flagged by distribution, without a post-hoc plausibility cutoff. B dates range **1970-02-08–2018-10-04**; A/C span the reported observation window. The oldest B date and large gaps are unresolved source-quality limitations, not evidence of acquisition in 1970.

**Eligible** means the anchor date exists, including dates outside the window. **Missing** is the complementary count among the same 15,175 IDs. Before/within/after categories partition eligible IDs, not all IDs. Distinct dates and size distribution include all eligible dates, including B dates outside the observation window. Missing has no zero-date cohort.

## Anchor validation results

| Anchor | Eligible | Missing | Before | Within | After | Cohort dates | Reported before | Reported on | UTC before | UTC on |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 4319 | 10856 | 0 | 4319 | 0 | 109 | 12 | 4319 | 13 | 4319 |
| B | 15175 | 0 | 9086 | 6078 | 11 | 861 | 1557 | 3856 | 3 | 4992 |
| C | 15175 | 0 | 0 | 15175 | 0 | 114 | 0 | 15175 | 0 | 15175 |

For A/C, reported activity comparisons share the anchor calendar. For B, reported-before/on columns are explicitly **mixed UTC-anchor vs reported-activity dates**. The UTC columns use valid event timestamp dates and an independent UTC sensitivity: A = selected first_open UTC date; B = first-touch UTC date; C = minimum valid event UTC date. C's UTC sensitivity does not convert an unknown reported timezone or necessarily select the same earliest event. These are date-coverage diagnostics, not retention or day-zero rates.

**A:** 4,322 first_open emissions across 4,319 IDs; 3 IDs have repeated emissions, 0 earliest-timestamp ties, 0 ambiguous tie-date IDs, 0 invalid first_open timestamps. There are 3,598 IDs with events before the first_open **timestamp**, including 3,585 on the same UTC day; only 12 have an earlier reported activity **date**, and 13 an earlier UTC date. Timestamp and calendar-day comparisons must not be required to match.

**B:** 0 missing and 0 inconsistent valid first-touch IDs; maximum distinct values per ID = 1. **34,128 absolute timestamp inversion events across 3,975 IDs** satisfy first_touch_ts > event_ts. Separately, first-touch UTC date > event UTC date occurs on **14 events**, while first-touch UTC date > reported event_date occurs on **140,684 events (mixed basis)**. First-touch UTC date differs from reported event_date on **5,266,932 events (mixed basis)**. Calendar inequalities neither identify nor replace absolute timestamp inversions. The mixed 1,557 IDs with earlier reported activity cannot be interpreted as 1,557 absolute timestamp errors; the consistent-UTC earlier-date count is 3 IDs. Differences can involve same-day order, calendar offsets, long histories and source anomalies; causes were not established.

**C:** all IDs have activity on their reported anchor date and none before it, as required by its construction; this is a logical invariant, not validation of installation semantics. The first-day cohort has 449 IDs and is left-truncated; the largest C cohort is 949 on 2018-06-18. First-observed dates later in the window can also hide unobserved earlier activity.

## Cohort-size distribution

| Anchor | Dates | Min | Approx P50 | Mean | Approx P90 | Approx P95 | Approx P99 | Max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 109 | 1 | 38 | 39.623853 | 56 | 64 | 68 | 71 |
| B | 861 | 1 | 11 | 17.624855 | 44 | 57 | 78 | 97 |
| C | 114 | 50 | 101 | 133.114035 | 174 | 375 | 545 | 949 |

Each distribution weights distinct nonempty cohort dates equally; means are IDs/dates. Approximate quantiles are not pooled across anchors. The CSV additionally retains all **1,084 aggregate anchor-date rows** and all 101 percentile points per anchor. No identifier or per-ID date is exported.

## Pairwise date comparisons

All comparisons use IDs with both relevant dates available, irrespective of observation-window membership or maturity. Common eligibility is pair-specific, not a common mature denominator. Signed difference is `DATE_DIFF(left_date, right_date, DAY)`: negative means left earlier; positive means left later. Equal/earlier/later partition common IDs. Medians of absolute differences are exact PERCENTILE_CONT; other percentiles are approximate, unweighted per ID.

| Pair | Basis | Common IDs | Equal | Left earlier | Left later | Exact median abs days | Approx P90/P95/P99 abs days | Signed range days |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-B | UTC sensitivity | 4319 | 4306 | 1 | 12 | 0.0 | 0 / 0 / 0 | -1..796 |
| A-B | mixed: A reported minus B UTC | 4319 | 2974 | 1333 | 12 | 0.0 | 1 / 1 / 1 | -1..796 |
| A-C | reported | 4319 | 4307 | 0 | 12 | 0.0 | 0 / 0 / 0 | 0..96 |
| B-C | UTC sensitivity: C earliest UTC event date | 15175 | 4989 | 10183 | 3 | 88.0 | 628 / 737 / 809 | -17724..1 |
| B-C | mixed: B UTC minus C reported | 15175 | 3458 | 10160 | 1557 | 88.0 | 628 / 737 / 809 | -17724..1 |

All pairwise exact medians of absolute gaps are zero except B–C (88 days on both bases). Approximate P50/P75/P90/P95/P99/max absolute gaps are:

- A–B mixed: 0/1/1/1/1/796 days.
- A–B UTC: 0/0/0/0/0/796 days.
- A–C reported: 0/0/0/0/0/96 days.
- B–C mixed and UTC: 88/366/628/737/809/17,724 days.

A–C signed histogram: 0:4307; 17:1; 23:2; 26:1; 27:1; 42:1; 55:1; 58:1; 74:1; 81:1; 91:1; 96:1. Twelve IDs have an A date 17–96 days later than C. A–B mixed: -1:1333; 0:2974; 83/139/203/231/326/348/357/380/487/488/641/796: one ID each. A–B UTC: -1:1; 0:4306; 84/139/204/232/326/348/357/381/487/488/641/796: one ID each. All **1,748 aggregate signed histogram rows**, including full B–C distributions, are retained in CSV22; every series sums to its common-ID count. Mixed-basis discrepancies alone are not timestamp-error evidence.

## Calendar maturity and censoring

For N = 1/7/30, require `anchor_date BETWEEN 2018-06-12 AND 2018-10-03` and `anchor_date + N days <= 2018-10-03`. Last eligible anchor dates are **2018-10-02 / 2018-09-26 / 2018-09-03** respectively. Out-of-window B anchors never enter these counts. Mature cohort dates count distinct actual nonempty anchor dates satisfying the same rule, not theoretical calendar dates.

| Anchor | N | Calendar-mature IDs | Mature cohort dates |
| --- | --- | --- | --- |
| A | 1 | 4251 | 108 |
| A | 7 | 3998 | 102 |
| A | 30 | 2963 | 79 |
| B | 1 | 6003 | 113 |
| B | 7 | 5715 | 107 |
| B | 30 | 4426 | 84 |
| C | 1 | 15079 | 113 |
| C | 7 | 14494 | 107 |
| C | 30 | 11782 | 84 |

**B maturity is provisional calendar arithmetic**, because its anchor calendar is UTC while observation-table coverage is reported-date based. It does not certify complete UTC follow-up, especially at the first/last UTC boundaries. UTC pair sensitivities do not apply maturity or claim complete UTC-day coverage. Late cohorts are right-censored for the corresponding N; lack of maturity is not failed return. Mature calendar coverage does not guarantee that all return activity was retained by the unknown source-selection process. Left truncation affects all observed anchors, especially C on the first observation day. No retention rate is calculated here.

## Local validation and compatible reconciliations

**409 local assertions PASS; 0 FAIL**, including **47 synthetic assertions**. Separately, the existing BigQuery safety-control test suite passes **22 tests** with mocks, without warehouse access.

- Eligibility + missing = total, date categories, per-date cohort sums and actual distinct dates reconcile for A/B/C.
- Recomputed all nine mature-ID/date counts directly from aggregate cohort rows; D30 <= D7 <= D1 for IDs and dates.
- Five common-ID totals reconcile with signed histograms and equal/earlier/later components; five exact absolute medians independently recovered from weighted histograms. Min/max signs and approximate-quantile order/endpoints checked. Approximate interior percentiles were not required to equal exact quantiles.
- Six aggregate table grains have unique keys; recursive export schema contains no user_pseudo_id. The one-row CSV is a container of aggregate objects, not a user-level table.
- **CSV12:** 13 assertions match IDs, first_open coverage/repetition, first-touch missingness/consistency/periods, absolute first_open ordering and both A–B histograms. Snapshot has no ties/invalid dates, so changed tie/date safeguards remain comparable.
- **CSV15:** C cohort size equals new_observed_users for all **114 dates**; total = 15,175. CSV15/16 observed population agrees for 114 dates. No E/G cohort substitution.
- **CSV09/10:** 5,700,000 rows and zero invalid relevant dates/timestamps reconcile; 34,128 absolute inversions match CSV10. NULL/blank IDs/date checks in CSV09 establish the valid-ID universe for these compatible comparisons.
- Synthetic cases cover inclusive cutoffs, day immediately after cutoff, start/end/outside-window dates, DATE_DIFF direction and NULLs, empty/all-NULL anchors, invalid/nonpositive/out-of-range timestamps, earlier timestamp with missing date, tied equal/conflicting/NULL dates, repeated/contradictory first-touch values and mixed-calendar mismatch without absolute inversion.

Final document checks also pass: all relative file links resolve in the three changed Markdown documents; all 12 recorded SQL/CSV fingerprints match; previous report finding blocks F01–F37 remain verbatim; git diff --check is clean. Only the five requested files are added/modified. These document checks are separate from the 409 analytical assertions.

Test counts describe this bounded review, not data representativeness or semantic certification. Individual histories were not exported/reprocessed. Some NULL/tie paths were only exercised by local models plus SQL review because the snapshot contains none. No requirement was imposed to match distinct calendar definitions.

Validation counts:

```json
{
  "total_assertions": 409,
  "by_group": {
    "unique aggregate keys": 6,
    "structure": 2,
    "anchor reconciliation": 21,
    "activity bounds": 12,
    "maturity": 24,
    "cohort size": 6,
    "quantile bounds": 8,
    "pair reconciliation": 25,
    "exact median": 5,
    "DATE_DIFF sign": 5,
    "CSV12": 13,
    "CSV15 daily C cohorts": 114,
    "CSV15 total": 1,
    "C semantics": 1,
    "CSV09/10": 2,
    "CSV10": 1,
    "CSV15/16 observed population": 114,
    "synthetic maturity": 21,
    "synthetic DATE_DIFF/NULL": 5,
    "synthetic first_open ties/NULL": 6,
    "synthetic calendar basis": 2,
    "synthetic C NULL": 3,
    "privacy": 1,
    "recursive aggregate privacy": 1,
    "synthetic timestamp validity": 5,
    "synthetic first_touch consistency": 4,
    "synthetic missing anchor": 1
  },
  "fail": 0
}
```

## Execution receipt and export handling

Existing client/project/location/ADC unchanged: project `YOUR_EXECUTION_PROJECT_ID`, region US. `execute_query(... allow_execution=True, maximum_bytes_billed=1073741824, log_path='PUBLIC_LOCAL_ARTIFACTS/phase26_step1_bigquery_log.jsonl')` performs same-text mandatory Dry Run, SELECT statement gate, fail-closed intent log, cache disabled and the byte cap on the actual job. One successful Dry Run and **one real analytical SELECT**. Initial sandbox network/DNS attempt was interrupted during OAuth before any job/preflight submission; it produced no estimate or executed SELECT. Network-authorized execution used the existing runner.

- Dry Run: **435,089,198 bytes = 0.405208392 GiB**, below 1 GiB.
- Actual processed: **435,089,198 bytes**; billed volume **435,159,040 bytes**. Billed volume is not evidence of a monetary charge.
- Job: `REDACTED_EXECUTION_ID`; completion logged 2026-12-08 07:51:43 UTC (09:51:43 Asia/Nicosia).
- First export failed locally because the unchanged exporter cannot JSON-serialize nested DATE values; it deleted the incomplete file. Read results of the **same completed job** with get_job/job.result, without another SELECT; serialize nested dates via isoformat, write a new `/tmp` CSV, validate, then copy aggregate-only CSV to the user-requested repository destination. No infrastructure/exporter code was modified.
- CSV schema: one row, seven JSON cells: diagnostics, anchor_summary, cohorts, cohort_size_distribution, maturity, pair_summary, pair_signed_distribution. Dates are ISO strings, integer counts/differences are numbers, missing values are JSON null. Standard-library consumers need `csv.field_size_limit(10_000_000)` for large JSON cells.

```jsonl
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "22_cohort_anchor_validation.sql", "estimated_bytes": 435089198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "22_cohort_anchor_validation.sql", "estimated_bytes": 435089198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "execution_submitting"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "22_cohort_anchor_validation.sql", "estimated_bytes": 435089198, "actual_bytes_processed": 435089198, "actual_bytes_billed": 435159040, "job_id": "REDACTED_EXECUTION_ID", "status": "execution_succeeded"}
```

## Preliminary recommendation and limitations

Use **C — First Observed Activity (all-event O, reported calendar)** as the provisional baseline for a future **observed-activity cohort** analysis: it covers all observed IDs, uses the same reported calendar as SQL15, and fully reconciles to New Observed Users. This is a measurement convention and does not upgrade retention readiness or validate acquisition/installation timing. A is useful as a separately labelled first_open sensitivity on its restricted population; compare common mature IDs before interpreting retention differences. B is useful as a UTC diagnostic/sensitivity, but the unknown reported timezone, pre-window anchors, extreme historical values and absolute inversions preclude treating its provisional maturity as validated follow-up.

Unknown daily selection/obfuscation and fixed 50,000 rows per day limit return capture and representativeness. Identity stability, missing prior history, event semantics and reported timezone remain unresolved. No filter removes conflicting records or old B anchors. No anchor is a confirmed install date, no cohort is claimed representative, and no causal inference is made. At the Step1 checkpoint Step2 was unstarted; the implemented common membership/activity contract is now documented in Step2 below. Actual retention computation remains outside these completed steps.

## Reproduction and immutable evidence

[SQL22](../sql/phase2/22_cohort_anchor_validation.sql) / [CSV22](../data/processed/phase2/22_cohort_anchor_validation.csv). Source SQL/CSV09,10,12,15,16 were not changed. Phase1, dependencies, infrastructure, billing/cloud settings were not changed. No PowerBI artifact or commit/push.

SHA-256 fingerprints of retained files used in this step:

- `sql/phase2/22_cohort_anchor_validation.sql`: `4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f`
- `data/processed/phase2/22_cohort_anchor_validation.csv`: `d326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541`
- `sql/phase2/09_daily_data_quality.sql`: `fcc2e74579cbd07b488dc021494a1107dc82184d46283ca69f3229991f7a5206`
- `data/processed/phase2/09_daily_data_quality.csv`: `f359f4d4daa9a17e7f2f28e3ebf60e544e42fc451a2d695f343af6f4a36492ad`
- `sql/phase2/10_timestamp_quality.sql`: `397674eacdaef05f14ddd44c0aea8c4944cb3d6784ac6e982b271a1db5605084`
- `data/processed/phase2/10_timestamp_quality.csv`: `28ad02766066b18f8512072aef63e8fc6e8613c31dcd19259c0e728a29ec9b1a`
- `sql/phase2/12_cohort_eligibility.sql`: `d6324560b2966f5dedb01a5ed85c75b151cead462295699449bd00204fc014ac`
- `unavailable:12_cohort_eligibility.csv`: `da87e94b2736d5910d7705ad5d3503180df73bebfbee67be4c0b651ebc27d6e9`
- `sql/phase2/15_daily_product_metrics.sql`: `9276975aca5ae4132fc07c0fa0f9c284bdc0d45644fdfec44fba37728b4d28ee`
- `data/processed/phase2/15_daily_product_metrics.csv`: `23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc`
- `sql/phase2/16_activity_definition_comparison.sql`: `ea31054592f89a108b61cdd233d8aeabcf830fff233ebb09d2604ae9ad312325`
- `data/processed/phase2/16_activity_definition_comparison.csv`: `d511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d`

### Local-only validation program

Run from repository root with the existing .venv; this program submits no queries. It writes its check summary only under /tmp.

```python
import csv,json,math,statistics
from pathlib import Path
from datetime import date,timedelta,datetime,timezone
from collections import Counter
csv.field_size_limit(10_000_000)

root=Path.cwd(); base=root/'data/processed/phase2'
def read(n): return list(csv.DictReader(next(base.glob(n+'_*')).open()))
raw=list(csv.DictReader((base/'22_cohort_anchor_validation.csv').open())); assert len(raw)==1
r={k:json.loads(v) for k,v in raw[0].items()}
checks=Counter()
def ck(group,condition):
    checks[group]+=1
    assert condition, (group,checks[group])
def unique(rows,keys): ck('unique aggregate keys',len(rows)==len({tuple(x[k] for k in keys) for x in rows}))
for name,keys in [('anchor_summary',['anchor']),('cohorts',['anchor','anchor_date']),('cohort_size_distribution',['anchor']),('maturity',['anchor','day_n']),('pair_summary',['pair','basis']),('pair_signed_distribution',['pair','basis','signed_days'])]: unique(r[name],keys)
a={x['anchor']:x for x in r['anchor_summary']}; d=r['diagnostics']; start=date(2018,6,12); end=date(2018,10,3)
ck('structure',set(a)=={'A','B','C'})
ck('structure',len(r['maturity'])==9 and len(r['pair_summary'])==5)
for anchor,x in a.items():
    cs=[v for v in r['cohorts'] if v['anchor']==anchor]
    ck('anchor reconciliation', x['eligible_ids']+x['missing_ids']==x['total_ids']==d['total_ids'])
    ck('anchor reconciliation',sum(x[k] for k in ['before_period_ids','within_period_ids','after_period_ids'])==x['eligible_ids'])
    ck('anchor reconciliation',sum(v['cohort_ids'] for v in cs)==x['eligible_ids'])
    ck('anchor reconciliation',len(cs)==x['distinct_cohort_dates'])
    for key in ['before','within','after']:
        f={'before':lambda z:z<start,'within':lambda z:start<=z<=end,'after':lambda z:z>end}[key]
        ck('anchor reconciliation',sum(v['cohort_ids'] for v in cs if f(date.fromisoformat(v['anchor_date'])))==x[key+'_period_ids'])
    for k in ['ids_with_reported_events_before_anchor','ids_with_reported_activity_on_anchor','ids_with_utc_events_before_utc_anchor','ids_with_utc_activity_on_utc_anchor']:
        ck('activity bounds',0<=x[k]<=x['eligible_ids'])
    ms=sorted([m for m in r['maturity'] if m['anchor']==anchor],key=lambda m:m['day_n'])
    for m in ms:
        eligible=[v for v in cs if start<=date.fromisoformat(v['anchor_date'])<=end-timedelta(days=m['day_n'])]
        ck('maturity',m['mature_ids']==sum(v['cohort_ids'] for v in eligible))
        ck('maturity',m['mature_cohort_dates']==len(eligible))
    ck('maturity',ms[2]['mature_ids']<=ms[1]['mature_ids']<=ms[0]['mature_ids']<=x['within_period_ids'])
    ck('maturity',ms[2]['mature_cohort_dates']<=ms[1]['mature_cohort_dates']<=ms[0]['mature_cohort_dates'])
    sizes=[v['cohort_ids'] for v in cs]; s=next(z for z in r['cohort_size_distribution'] if z['anchor']==anchor)
    ck('cohort size',s['min_cohort_ids']==min(sizes) and s['max_cohort_ids']==max(sizes) and s['cohort_dates']==len(sizes))
    ck('cohort size',math.isclose(s['mean_cohort_ids'],statistics.mean(sizes),rel_tol=1e-12))
    q=s['approx_size_percentiles'];ck('quantile bounds',len(q)==101 and q==sorted(q) and q[0]==min(sizes) and q[-1]==max(sizes))
for p in r['pair_summary']:
    ds=[v for v in r['pair_signed_distribution'] if (v['pair'],v['basis'])==(p['pair'],p['basis'])]
    ck('pair reconciliation',sum(v['ids'] for v in ds)==p['common_eligible_ids']==p['equal_dates']+p['left_earlier_dates']+p['left_later_dates'])
    for key,fn in [('equal_dates',lambda z:z==0),('left_earlier_dates',lambda z:z<0),('left_later_dates',lambda z:z>0)]:
        ck('pair reconciliation',sum(v['ids'] for v in ds if fn(v['signed_days']))==p[key])
    lft,rgt=p['pair'].split('-');ck('pair reconciliation',p['common_eligible_ids']==min(a[lft]['eligible_ids'],a[rgt]['eligible_ids'])) # B/C cover every ID in this result
    values=[abs(v['signed_days']) for v in ds for _ in range(v['ids'])]
    ck('exact median',statistics.median(values)==p['exact_median_abs_days'])
    ck('DATE_DIFF sign',min(v['signed_days'] for v in ds)==p['min_signed_days'] and max(v['signed_days'] for v in ds)==p['max_signed_days'])
    q=p['approx_abs_percentiles'];ck('quantile bounds',len(q)==101 and q==sorted(q) and q[0]==min(values) and q[-1]==max(values))
prior=read('12')[0]
mapping={'total_ids':'total_identifiers','ids_with_first_open':'identifiers_with_first_open','ids_with_repeated_first_open':'identifiers_with_multiple_first_open','ids_missing_valid_first_touch':'identifiers_without_valid_first_touch','ids_with_inconsistent_first_touch':'identifiers_with_multiple_first_touch','ids_activity_before_first_open_timestamp':'identifiers_with_activity_before_first_open','ids_activity_before_first_open_same_utc_day':'activity_before_first_open_same_utc_day'}
for new,old in mapping.items():ck('CSV12',d[new]==int(prior[old]))
ck('CSV12',a['A']['missing_ids']==int(prior['identifiers_without_first_open']))
for cat in json.loads(prior['first_touch_period_distribution']):
    ck('CSV12',a['B'][cat['first_touch_period'].split('_')[0]+'_period_ids']==cat['identifier_count'])
for col,basis in [('first_open_utc_date_difference_distribution','UTC sensitivity'),('first_open_reported_date_difference_distribution','mixed: A reported minus B UTC')]:
    old={int(z['day_difference']):z['identifier_count'] for z in json.loads(prior[col]) if z['day_difference']!='no_first_open'}
    new={z['signed_days']:z['ids'] for z in r['pair_signed_distribution'] if z['pair']=='A-B' and z['basis']==basis}
    ck('CSV12',old==new)
p15=read('15');c_cohorts={z['anchor_date']:z['cohort_ids'] for z in r['cohorts'] if z['anchor']=='C'}
for z in p15:ck('CSV15 daily C cohorts',c_cohorts.get(z['activity_date'],0)==int(z['new_observed_users']))
ck('CSV15 total',sum(int(z['new_observed_users']) for z in p15)==a['C']['eligible_ids'])
ck('C semantics',a['C']['ids_with_reported_events_before_anchor']==0 and a['C']['ids_with_reported_activity_on_anchor']==a['C']['eligible_ids'])
p09=read('09');p10=read('10')[0];p16=read('16')
ck('CSV09/10',d['total_events']==sum(int(z['event_count']) for z in p09)==int(p10['total_events']))
ck('CSV10',d['first_touch_absolute_inversion_events']==int(p10['first_touch_after_event_count']))
ck('CSV09/10',d['invalid_event_timestamp_events']==d['invalid_touch_timestamp_events']==d['invalid_reported_date_events']==0)
for x,y in zip(p15,p16):ck('CSV15/16 observed population',x['activity_date']==y['activity_date'] and x['observed_dau']==y['observed_dau'])
# Local model of SQL DATE_DIFF, inclusive maturity, NULL and tie policy.
def mature(anchor,n):return anchor is not None and start<=anchor<=end and anchor+timedelta(days=n)<=end
def diff(left,right):return None if left is None or right is None else (left-right).days
for n in [1,7,30]:
    cutoff=end-timedelta(days=n)
    for anchor,expected in [(cutoff,True),(cutoff+timedelta(days=1),False),(start,True),(start-timedelta(days=1),False),(end,False),(end+timedelta(days=1),False),(None,False)]:ck('synthetic maturity',mature(anchor,n)==expected)
for lft,rgt,expected in [(start,end,-113),(end,start,113),(start,start,0),(None,start,None),(start,None,None)]:ck('synthetic DATE_DIFF/NULL',diff(lft,rgt)==expected)
def select_open(rows):
    valid=[z for z in rows if z[0] is not None]
    if not valid:return None,0,False
    first=min(z[0] for z in valid); ties=[z[1] for z in valid if z[0]==first];dates=[z for z in ties if z is not None]
    return min(dates) if dates else None,len(ties),len(set(ties))>1
for rows,expected in [([], (None,0,False)), ([(None,start)],(None,0,False)), ([(1,None),(2,start)],(None,1,False)), ([(1,end),(1,start)],(start,2,True)), ([(1,start),(1,start)],(start,2,False)), ([(1,None),(1,start)],(start,2,True))]:ck('synthetic first_open ties/NULL',select_open(rows)==expected)
# An absolute inversion can coexist with equal dates; a date mismatch can occur
# without an absolute inversion. UTC midnight vs reported prior day is explicit.
event=datetime(2018,6,13,0,30,tzinfo=timezone.utc); touch=event-timedelta(minutes=1)
ck('synthetic calendar basis',not touch>event and touch.date()>start)
ck('synthetic calendar basis',(event+timedelta(minutes=1))>event and (event+timedelta(minutes=1)).date()==event.date())
for dates,expected in [([],None),([None],None),([None,end,start],start)]:ck('synthetic C NULL',min([z for z in dates if z is not None],default=None)==expected)
ck('privacy',all('user_pseudo_id' not in key for key in raw[0]))
print(json.dumps({'total_assertions':sum(checks.values()),'by_group':dict(checks),'fail':0},indent=2))
Path('PUBLIC_LOCAL_ARTIFACTS/phase26_validation_results.json').write_text(json.dumps({'total_assertions':sum(checks.values()),'by_group':dict(checks),'fail':0},indent=2))
# Additional recursive privacy/schema and invalid timestamp model checks.
def keys_recursive(v):
    if isinstance(v,dict):
        for k,x in v.items():yield k;yield from keys_recursive(x)
    elif isinstance(v,list):
        for x in v:yield from keys_recursive(x)
ck('recursive aggregate privacy','user_pseudo_id' not in set(keys_recursive(r)))
def valid_micros(x):
    if x is None or x<=0:return None
    try:return datetime(1970,1,1,tzinfo=timezone.utc)+timedelta(microseconds=x)
    except (OverflowError,ValueError):return None
for x,expected in [(None,False),(0,False),(-1,False),(253402300800000000,False),(1528786810908005,True)]:ck('synthetic timestamp validity', (valid_micros(x) is not None)==expected)
for vals,expected in [([], (None,0)),([None],(None,0)),([None,1,1],(1,1)),([2,1],(1,2))]:
    usable=[z for z in vals if z is not None];ck('synthetic first_touch consistency',(min(usable,default=None),len(set(usable)))==expected)
# No anchor must remain missing, rather than becoming a zero-date.
ck('synthetic missing anchor',diff(None,None) is None and not mature(None,1))
result={'total_assertions':sum(checks.values()),'by_group':dict(checks),'fail':0}
print('FINAL',json.dumps(result,indent=2));Path('PUBLIC_LOCAL_ARTIFACTS/phase26_validation_results.json').write_text(json.dumps(result,indent=2))
```


## Step 2 — Cohort Construction (2026-12-08)

**Completed; Phase2.6 In Progress. Step3 has not started.** [SQL23](../sql/phase2/23_cohort_construction.sql) / [CSV23](../data/processed/phase2/23_cohort_construction.csv). New evidence used SQL/CSV15,16,20,22 and existing Phase2 documentation only. No Phase1 reread.

### Common membership and activity flags

Primary anchor is now implemented as **C — First Observed Activity**: MIN(valid reported event_date) over every recorded event type for an eligible exact user_pseudo_id in the full available 2018-06-12–2018-10-03 sample. NULL/blank IDs are excluded without trimming/merging valid IDs. Valid date means an exact eight-digit string successfully parsed with SAFE.PARSE_DATE and within the observation window. No event_timestamp or first-touch requirement, parameter flattening, source deduplication or activity-specific acquisition rule is applied. These cohorts are first-observed, not confirmed installation/acquisition cohorts.

Pipeline: events → **one ID × activity_date user-day** with LOGICAL_OR O/E/G flags → MIN(activity_date) per ID on those user-days → DATE_DIFF(activity_date, cohort_date, DAY) → **one membership row per ID** → one aggregate per cohort_date. O is any recorded event; the 16 G and 19 E event names match SQL16 and SQL20 exactly. COALESCE maps a NULL event-name allowlist test to FALSE for E/G, while O remains TRUE. This does not change the retained definitions or results; it makes the unknown-event edge explicit. No E/G first-activity dates are used as anchors.

**Cohort membership and return activity are different contracts.** The same anchor, member set and cohort_size apply to all three activity definitions. A technical or other nonqualifying D0 event establishes membership through O; subsequent gameplay does not move the anchor. E/G counts describe qualifying activity among those members. D0 E/G need not equal cohort_size. No D1/D7/D30 return counts, rates or retention matrix were calculated.

The observed sample has **114 nonempty consecutive cohort dates**, 15,175 members, mean size **133.114035088**, exact median **101**, minimum **50 on 2018-08-15**, maximum **949 on 2018-06-18**. Every cohort size matches New Observed Users CSV15 and anchor C CSV22 on its date.

### D0 activity and full-period user-day diagnostics

| Measure | Observed | Engagement | Gameplay |
|---|---:|---:|---:|
| D0 distinct common-cohort IDs | 15,175 | 11,374 | 11,220 |
| Full-period user-days grouped by cohort membership | 59,037 | 50,173 | 49,880 |

**3,801 IDs have no qualifying E activity on D0; 3,955 have no qualifying G activity on D0.** All114 cohorts have D0 E/G counts below cohort_size. This is not failure to return or proof that these members never engage/play later. D0 O equals cohort_size for every date and 0 <= D0 G <= D0 E <= D0 O holds everywhere. O/E/G counts overlap and must not be added across definitions.

The three user-day totals match CSV16 summed daily DAU and CSV20 independent daily_active_users, and O also matches CSV15. This comparison uses CSV20 **event-date DAU**, not session-start users, events or spans. SQL20 has a timestamp eligibility filter; equality is verified for this snapshot, not assumed for future data. Cohort-grouped histories preserve 5,700,000 original events. All cohort-level multiple-anchor, invalid-D0-membership, duplicate-user-day and negative-age diagnostics are zero. The query has no joins or activity-definition expansion that could multiply membership; SQL grouping and diagnostic counts plus an independent set-based synthetic model check double counting. Individual membership rows are not exported or independently reconstructed from raw data locally.

### Follow-up and maturity

`available_followup_days = DATE_DIFF(DATE '2018-10-03', cohort_date, DAY)`; range 0..113. D0 has age0, so no +1 is added to elapsed follow-up. N is mature exactly when anchor+N <= October3, inclusive, on the **reported calendar**. Final mature anchor dates are October2 / September26 / September3 for N1/7/30. September3 is exactly D30-mature; September4 is not. October3 has zero available follow-up and all three flags FALSE.

| Horizon | Mature IDs | Mature cohort dates | Last mature anchor |
|---|---:|---:|---|
| D1 | 15,079 | 113 | 2018-10-02 |
| D7 | 14,494 | 107 | 2018-09-26 |
| D30 | 11,782 | 84 | 2018-09-03 |

These match CSV22 C, with D30 <= D7 <= D1. Flags express calendar eligibility, not activity or retained users. Right-censored cohorts are unavailable for the corresponding horizon, not zero returns. Calendar coverage does not guarantee complete source capture. C's first-day cohort of449 is left-truncated; later first-observed dates may also hide prior history.

### CSV and future Power BI contract

CSV23 has **114 rows × 17 columns**, one row per cohort_date with no NULLs in this snapshot. No user_pseudo_id, individual assignments, arrays, user-day records or return matrix are exported. Date is ISO YYYY-MM-DD, booleans are True/False and counts are nonnegative integers. Invalid IDs/dates are excluded before membership; the preserved 5,700,000-event total and retained source diagnostics support no exclusion loss here. No zero-cohort calendar scaffold is generated: this snapshot genuinely has114 nonempty dates; in another sample, absent cohorts must not be silently invented as zero or treated as source coverage gaps.

| Field | BigQuery / Power BI type | Meaning and aggregation |
|---|---|---|
| cohort_date | DATE / Date | Unique non-NULL primary key; reported first-observation date, not UTC or install date. |
| cohort_size | INT64 / Whole Number | Distinct common-membership IDs. SUM across disjoint cohort rows is valid. |
| available_followup_days | INT64 / Whole Number | End date minus anchor; 0..113; not additive. Use selected-row value or explicitly labelled MIN/MAX. |
| is_d1_mature, is_d7_mature, is_d30_mature | BOOL / Boolean | Horizon eligibility, not return outcomes. Do not SUM flags as IDs; count rows for dates or SUM cohort_size with the corresponding flag filter. |
| d0_observed_users | INT64 / Whole Number | Common-cohort IDs observed on D0; equals cohort_size. Additive across cohorts. |
| d0_engagement_users | INT64 / Whole Number | Common-cohort IDs with qualifying E on D0; additive across cohorts. |
| d0_gameplay_users | INT64 / Whole Number | Common-cohort IDs with qualifying G on D0; additive across cohorts. |
| observed_user_days | INT64 / Whole Number | All observed ID-days in the full observation period belonging to this cohort; additive across cohorts, not distinct IDs or activity on cohort_date. |
| engagement_user_days | INT64 / Whole Number | Full-period qualifying E ID-days for common cohort members; additive across cohorts. |
| gameplay_user_days | INT64 / Whole Number | Full-period qualifying G ID-days for common cohort members; additive across cohorts. |
| negative_age_user_days | INT64 / Whole Number | ID-days with activity_date before cohort_date; expected zero; additive. |
| multiple_anchor_ids | INT64 / Whole Number | IDs with anchor_count != 1 before final membership reduction; expected zero; additive. |
| invalid_d0_membership_ids | INT64 / Whole Number | IDs without exactly one observed D0 user-day; expected zero; additive. |
| duplicate_user_day_count | INT64 / Whole Number | Rows minus distinct activity dates within each ID; expected zero; additive. |
| source_event_count | INT64 / Whole Number | Original emissions in the cohort's full-period histories; duplicates retained; additive across cohorts, not events on cohort_date. |

Use a cohort-date dimension with a one-to-many, single-direction relationship from its unique date key to this fact table (currently one row per date). Cohort-date filters select **entry cohorts**, not activity dates. Full-period user-day/event diagnostics cannot be sliced into arbitrary activity-date ranges from this CSV. Do not join CSV23 directly to daily-session facts on cohort_date and interpret the join as common membership; CSV20 uses event-date DAU and session-start attribution, without a cohort key. A separate, explicitly governed return fact would be needed for future cohort-age/definition filtering; it is not built here.

D0 counts overlap across activity definitions, so never SUM O+E+G as users. Cohort_size is additive across disjoint cohorts in this file, but a future return matrix must not SUM a repeated denominator across ages or definitions. Maturity changes the cohort denominator via a flag filter, not by subtracting late-cohort members as nonreturns. For future combined-cohort rates, aggregate matching numerators/eligible denominators; do not average cohort rates. No such rates or DAX execution are implemented now.

### Validation — expected/actual

**3,765 local assertions PASS; FAIL=0, including 27 synthetic assertions.** Counts include repeated per-cell type/invariant checks and45 previous-SQL/CSV fingerprint checks, not independent validations of behavioral meaning. Three-horizon date arithmetic is cross-checked with both DATE_ADD and DATE_DIFF. All114 dates match both retained cohort references. Exact median is independently calculated from aggregate sizes, not a pooled approximate quantile. Local comparisons and tests submit no queries.

| Check | Expected | Actual | Status |
| --- | --- | --- | --- |
| cohort rows | 114 | 114 | PASS |
| unique cohort dates | 114 | 114 | PASS |
| consecutive dates | True | True | PASS |
| NULL keys | 0 | 0 | PASS |
| total cohort size | 15175 | 15175 | PASS |
| minimum cohort size | 50 | 50 | PASS |
| maximum cohort size | 949 | 949 | PASS |
| observed_user_days | 59037 | 59037 | PASS |
| engagement_user_days | 50173 | 50173 | PASS |
| gameplay_user_days | 49880 | 49880 | PASS |
| source_event_count | 5700000 | 5700000 | PASS |
| negative_age_user_days | 0 | 0 | PASS |
| multiple_anchor_ids | 0 | 0 | PASS |
| invalid_d0_membership_ids | 0 | 0 | PASS |
| duplicate_user_day_count | 0 | 0 | PASS |
| D1 mature IDs | 15079 | 15079 | PASS |
| D1 mature dates | 113 | 113 | PASS |
| D7 mature IDs | 14494 | 14494 | PASS |
| D7 mature dates | 107 | 107 | PASS |
| D30 mature IDs | 11782 | 11782 | PASS |
| D30 mature dates | 84 | 84 | PASS |
| Observed user-days vs CSV16 | 59037 | 59037 | PASS |
| Observed user-days vs CSV20 independent DAU | 59037 | 59037 | PASS |
| Engagement user-days vs CSV16 | 50173 | 50173 | PASS |
| Engagement user-days vs CSV20 independent DAU | 50173 | 50173 | PASS |
| Gameplay user-days vs CSV16 | 49880 | 49880 | PASS |
| Gameplay user-days vs CSV20 independent DAU | 49880 | 49880 | PASS |
| Observed user-days vs CSV15 | 59037 | 59037 | PASS |
| D1 IDs vs CSV22 | 15079 | 15079 | PASS |
| D1 dates vs CSV22 | 113 | 113 | PASS |
| D7 IDs vs CSV22 | 14494 | 14494 | PASS |
| D7 dates vs CSV22 | 107 | 107 | PASS |
| D30 IDs vs CSV22 | 11782 | 11782 | PASS |
| D30 dates vs CSV22 | 84 | 84 | PASS |


Synthetic cases: multiple events per ID-day; multiple activity dates; technical-only D0 with later gameplay; repeated-event invariance; common membership for O/E/G; first-day/end-day boundaries; exact D30 cutoff and next day; empty/NULL/blank/date exclusions; NULL event name; preserving exact valid IDs. The independent set-based model collapses duplicate events and confirms that later G does not create a new cohort. All27 synthetic assertions pass. The SQL itself was validated by the successful BigQuery Dry Run and executed once; local synthetic models do not replace raw per-ID reprocessing.

Validation breakdown:

```json
{
  "types": 1824,
  "expected/actual": 34,
  "CSV15 daily cohort": 114,
  "CSV22 daily cohort": 114,
  "row invariants": 570,
  "followup": 114,
  "maturity date add vs diff": 342,
  "maturity nesting": 114,
  "per-cohort diagnostics": 456,
  "SQL contract": 10,
  "aggregate privacy": 1,
  "synthetic multiple events one user-day": 1,
  "synthetic tech D0 qualifies O only": 1,
  "synthetic later gameplay does not move anchor": 1,
  "synthetic multiple activity dates one membership": 1,
  "synthetic duplicate events invariant": 1,
  "synthetic one anchor per ID": 1,
  "synthetic nonnegative ages": 1,
  "synthetic empty input": 1,
  "synthetic NULL blank invalid date excluded": 1,
  "synthetic unknown event still O": 1,
  "synthetic valid IDs not trimmed/merged": 1,
  "synthetic only technical whole history": 1,
  "synthetic outside dates excluded": 1,
  "synthetic maturity boundaries": 12,
  "synthetic last observation date": 1,
  "synthetic exact D30": 1,
  "previous SQL/CSV immutable": 45
}
```

### Execution receipt

Existing BigQuery runner/project/ADC/location and safety controls unchanged. Explicit execution opt-in; SELECT gate; constant table suffix; fail-closed intent log; cache disabled; 1 GiB cap. **One failed syntax Dry Run, one successful corrected Dry Run and exactly one real analytical SELECT.** The first preflight rejected a generated LOGICAL_OR expression; no real SELECT was submitted for that draft. The final allowlists were checked against SQL16/20 before the successful preflight.

- Final Dry Run estimate: **343,889,198 bytes (0.320271773 GiB)** <=1 GiB.
- Actual processed: **343,889,198 bytes**; billed volume **343,932,928 bytes** (not a monetary charge claim).
- Job `REDACTED_EXECUTION_ID`, completion logged 2026-12-08 08:20:47 UTC / 10:20:47 Asia/Nicosia.
- Aggregate-only export via unchanged export_results to `PUBLIC_LOCAL_ARTIFACTS/23_cohort_construction.csv`, validated and copied to the explicitly requested repository path. No second SELECT or result-recovery query.

```jsonl
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "23_cohort_construction.sql", "estimated_bytes": null, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_failed"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "23_cohort_construction.sql", "estimated_bytes": 343889198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "23_cohort_construction.sql", "estimated_bytes": 343889198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "execution_submitting"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "23_cohort_construction.sql", "estimated_bytes": 343889198, "actual_bytes_processed": 343889198, "actual_bytes_billed": 343932928, "job_id": "REDACTED_EXECUTION_ID", "status": "execution_succeeded"}
```

### Status and limitations

Cohort construction is completed for this sample and shared membership contract. **Substantive retention interpretation remains Requires Validation**. Unknown event selection (50,000 rows/day), obfuscation, identity stability, unknown reported timezone, left truncation, incomplete capture and right censoring remain. O/E/G semantic statuses and definitions are unchanged. Only the new D0 activity finding F43 is added to the cumulative report; existing cohort size and maturity evidence is reconciled, not re-labelled as newly discovered acquisition performance. No Step3, retention rates/matrix, PowerBI artifact, commit/push or cloud/dependency/infrastructure change.

Final verification: the existing mock BigQuery safety suite passes **22 tests**. The documented Step2 validation program reproduces all3,765 assertions from the retained CSV; all relative file links in the four updated documents resolve, all Step2 evidence fingerprints match, and prior report finding blocks F01–F42 remain verbatim. git diff --check passes. These document/safety checks are separate from the3,765 analytical assertions. Only the six requested files were added/modified.

### Step2 evidence fingerprints

- `sql/phase2/23_cohort_construction.sql`: `6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49`
- `data/processed/phase2/23_cohort_construction.csv`: `5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93`
- `sql/phase2/15_daily_product_metrics.sql`: `9276975aca5ae4132fc07c0fa0f9c284bdc0d45644fdfec44fba37728b4d28ee`
- `data/processed/phase2/15_daily_product_metrics.csv`: `23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc`
- `sql/phase2/16_activity_definition_comparison.sql`: `ea31054592f89a108b61cdd233d8aeabcf830fff233ebb09d2604ae9ad312325`
- `data/processed/phase2/16_activity_definition_comparison.csv`: `d511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d`
- `sql/phase2/20_daily_session_metrics.sql`: `dd2f107f61ff29aeae0a82a00fdb6ba0fece9a23829a3d6618799e0318501d38`
- `unavailable:20_daily_session_metrics.csv`: `e468acd6011a1c7d26d6293fcfa3cce426340c56f35307585db8a17dc63d894e`
- `sql/phase2/22_cohort_anchor_validation.sql`: `4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f`
- `data/processed/phase2/22_cohort_anchor_validation.csv`: `d326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541`

### Step2 reproducible local validation

Run from repository root with existing .venv; output is written only to /tmp. No queries are submitted.

```python
import csv,json,re,statistics,hashlib
from pathlib import Path
from datetime import date,timedelta
from collections import Counter,defaultdict
csv.field_size_limit(10_000_000)
base=Path('data/processed/phase2');checks=Counter();results=[]
def check(group,condition):
 checks[group]+=1
 assert condition,(group,checks[group])
def expected(name,exp,actual):
 check('expected/actual',exp==actual);results.append({'check':name,'expected':exp,'actual':actual,'status':'PASS'})
def read(n):return list(csv.DictReader(next(base.glob(n+'_*')).open()))
rows=list(csv.DictReader((base/'23_cohort_construction.csv').open()))
flags=['is_d1_mature','is_d7_mature','is_d30_mature']
for r in rows:
 for k in r:
  if k=='cohort_date':r[k]=date.fromisoformat(r[k])
  elif k in flags:
   check('types',r[k] in ['True','False']);r[k]=r[k]=='True'
  else:check('types',r[k]!='');r[k]=int(r[k])
start=date(2018,6,12);end=date(2018,10,3)
expected('cohort rows',114,len(rows));expected('unique cohort dates',114,len({r['cohort_date'] for r in rows}))
expected('consecutive dates',True,[r['cohort_date'] for r in rows]==[start+timedelta(days=n) for n in range(114)])
expected('NULL keys',0,sum(r['cohort_date'] is None for r in rows))
expected('total cohort size',15175,sum(r['cohort_size'] for r in rows))
expected('minimum cohort size',50,min(r['cohort_size'] for r in rows));expected('maximum cohort size',949,max(r['cohort_size'] for r in rows))
for key,value in [('observed_user_days',59037),('engagement_user_days',50173),('gameplay_user_days',49880),('source_event_count',5700000),('negative_age_user_days',0),('multiple_anchor_ids',0),('invalid_d0_membership_ids',0),('duplicate_user_day_count',0)]:expected(key,value,sum(r[key] for r in rows))
for n,ids,dates in [(1,15079,113),(7,14494,107),(30,11782,84)]:
 expected(f'D{n} mature IDs',ids,sum(r['cohort_size'] for r in rows if r[f'is_d{n}_mature']))
 expected(f'D{n} mature dates',dates,sum(r[f'is_d{n}_mature'] for r in rows))
p15={date.fromisoformat(x['activity_date']):x for x in read('15')}
p16=read('16');p20=read('20');p22={k:json.loads(v) for k,v in read('22')[0].items()}
c22={date.fromisoformat(x['anchor_date']):x['cohort_ids'] for x in p22['cohorts'] if x['anchor']=='C'}
for r in rows:
 day=r['cohort_date'];check('CSV15 daily cohort',r['cohort_size']==int(p15[day]['new_observed_users']));check('CSV22 daily cohort',r['cohort_size']==c22[day])
 check('row invariants',r['cohort_size']==r['d0_observed_users']>0)
 check('row invariants',0<=r['d0_gameplay_users']<=r['d0_engagement_users']<=r['d0_observed_users'])
 check('row invariants',r['d0_observed_users']<=r['observed_user_days'] and r['d0_engagement_users']<=r['engagement_user_days'] and r['d0_gameplay_users']<=r['gameplay_user_days'])
 check('row invariants',0<=r['gameplay_user_days']<=r['engagement_user_days']<=r['observed_user_days'])
 check('row invariants',r['source_event_count']>=r['observed_user_days'])
 check('followup',r['available_followup_days']==(end-day).days and 0<=r['available_followup_days']<=113)
 for n in [1,7,30]:check('maturity date add vs diff',r[f'is_d{n}_mature']==(r['available_followup_days']>=n)==(day+timedelta(days=n)<=end))
 check('maturity nesting',r['is_d30_mature']<=r['is_d7_mature']<=r['is_d1_mature'])
 for key in ['negative_age_user_days','multiple_anchor_ids','invalid_d0_membership_ids','duplicate_user_day_count']:check('per-cohort diagnostics',r[key]==0)
for definition,p16key,p23key in [('Observed','observed_dau','observed_user_days'),('Engagement','engagement_dau','engagement_user_days'),('Gameplay','gameplay_dau','gameplay_user_days')]:
 actual=sum(r[p23key] for r in rows)
 expected(f'{definition} user-days vs CSV16',sum(int(r[p16key]) for r in p16),actual)
 expected(f'{definition} user-days vs CSV20 independent DAU',sum(int(r['daily_active_users']) for r in p20 if r['activity_definition']==definition),actual)
expected('Observed user-days vs CSV15',sum(int(r['observed_dau']) for r in p15.values()),sum(r['observed_user_days'] for r in rows))
for n in [1,7,30]:
 m=next(x for x in p22['maturity'] if x['anchor']=='C' and x['day_n']==n)
 expected(f'D{n} IDs vs CSV22',m['mature_ids'],sum(r['cohort_size'] for r in rows if r[f'is_d{n}_mature']))
 expected(f'D{n} dates vs CSV22',m['mature_cohort_dates'],sum(r[f'is_d{n}_mature'] for r in rows))
# Verify unchanged event allowlists in SQL16,20,23, including ordering.
def lists(sql):return [re.findall(r"'([^']+)'",x) for x in re.findall(r'event_name IN \((.*?)\)',sql,re.S)]
s16=Path('sql/phase2/16_activity_definition_comparison.sql').read_text();s20=Path('sql/phase2/20_daily_session_metrics.sql').read_text();s23=Path('sql/phase2/23_cohort_construction.sql').read_text()
check('SQL contract',lists(s16)==lists(s20)==lists(s23))
gameplay,engagement=map(set,lists(s16));check('SQL contract',gameplay<engagement)
for text in ['LOGICAL_OR(TRUE)','GROUP BY user_pseudo_id, activity_date','MIN(activity_date) OVER (PARTITION BY user_pseudo_id)','DATE_DIFF(activity_date, cohort_date, DAY)','GROUP BY user_pseudo_id',"_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'"]:
 check('SQL contract',text in s23)
check('SQL contract','event_timestamp' not in s23 and 'user_first_touch_timestamp' not in s23)
check('SQL contract','JOIN' not in s23 and 'UNNEST' not in s23)
check('aggregate privacy','user_pseudo_id' not in rows[0])
# Independent set-based model: repeated emissions collapse, all-event first date
# fixes membership before any activity-specific counting.
def model(events):
 observed=set();eng=set();game=set()
 for uid,day,name in events:
  if uid is None or not uid.strip() or day is None or not(start<=day<=end):continue
  pair=(uid,day);observed.add(pair)
  if name in engagement:eng.add(pair)
  if name in gameplay:game.add(pair)
 anchors={uid:min(d for u,d in observed if u==uid) for uid,_ in observed}
 cohorts={}
 for day in sorted(set(anchors.values())):
  members={u for u,d in anchors.items() if d==day}
  cohorts[day]={'size':len(members),'d0_o':sum((u,day) in observed for u in members),'d0_e':sum((u,day) in eng for u in members),'d0_g':sum((u,day) in game for u in members),'o':sum(u in members for u,d in observed),'e':sum(u in members for u,d in eng),'g':sum(u in members for u,d in game)}
 return anchors,cohorts,observed
cases=[('tech',start,'first_open'),('tech',start,'screen_view'),('tech',start,'screen_view'),('tech',start+timedelta(days=1),'level_start'),('tech',start+timedelta(days=1),'level_start'),('eng',start,'select_content'),('game',start,'level_start'),('game',start,'level_end'),('game',start+timedelta(days=4),'level_start'),('last',end,'first_open'),('exact30',end-timedelta(days=30),'screen_view'),('short30',end-timedelta(days=29),'screen_view')]
anchors,cohorts,ud=model(cases)
for name,condition in [
 ('multiple events one user-day',cohorts[start]['size']==3 and cohorts[start]['d0_o']==3),
 ('tech D0 qualifies O only',cohorts[start]['d0_e']==2 and cohorts[start]['d0_g']==1),
 ('later gameplay does not move anchor',anchors['tech']==start),
 ('multiple activity dates one membership',cohorts[start]['o']==5 and cohorts[start]['e']==4 and cohorts[start]['g']==3),
 ('duplicate events invariant',model(cases)==model(cases+cases)),
 ('one anchor per ID',len(anchors)==6 and sum(c['size'] for c in cohorts.values())==6),
 ('nonnegative ages',all((d-anchors[u]).days>=0 for u,d in ud)),
 ('empty input',model([])==({}, {}, set())),
 ('NULL blank invalid date excluded',model([(None,start,'level_start'),('',start,'level_start'),('  ',start,'level_start'),('x',None,'level_start')])==({}, {}, set())),
 ('unknown event still O',model([('u',start,None)])[1][start]=={'size':1,'d0_o':1,'d0_e':0,'d0_g':0,'o':1,'e':0,'g':0}),
 ('valid IDs not trimmed/merged',len(model([('u',start,'level_start'),(' u ',start,'level_start')])[0])==2),
 ('only technical whole history',model([('u',start,'first_open')])[1][start]['d0_e']==0),
 ('outside dates excluded',model([('u',start-timedelta(days=1),'level_start'),('u',end+timedelta(days=1),'level_start')])==({}, {}, set()))]:check('synthetic '+name,condition)
for n in [1,7,30]:
 cutoff=end-timedelta(days=n)
 for day,exp in [(cutoff,True),(cutoff+timedelta(days=1),False),(start,True),(end,False)]:check('synthetic maturity boundaries',((end-day).days>=n)==(day+timedelta(days=n)<=end)==exp)
check('synthetic last observation date',(end-end).days==0 and not any(end+timedelta(days=n)<=end for n in [1,7,30]))
check('synthetic exact D30',((end-(end-timedelta(days=30))).days==30) and end-timedelta(days=30)+timedelta(days=30)==end)
# The production path is join-free: assignment uniqueness and user-day
# uniqueness have aggregate warehouse diagnostics as well as local models.
before={'sql/phase2/07_event_parameter_inventory_sample.sql': '3864d073dff997a2e6232212019d0fa2c101b002e90b20d91d1c4b8324a3aa10', 'sql/phase2/14_numeric_parameter_quality.sql': '46e6c1bfd253f1fe107c752a5a4f27d19e325675550887f068f5ca24122da78e', 'sql/phase2/22_cohort_anchor_validation.sql': '4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f', 'sql/phase2/15_daily_product_metrics.sql': '9276975aca5ae4132fc07c0fa0f9c284bdc0d45644fdfec44fba37728b4d28ee', 'sql/phase2/11_duplicate_candidates.sql': '2715c528149ea078ea5890f7bd1d18d1ab1b78b13c0d9eb097a8eaff2efa88b9', 'sql/phase2/04_dataset_overview.sql': '2ab2b324bc19eeb4d3cf55b2b3e64cead49f812ce87484be274bad655645b8c1', 'sql/phase2/02_observation_period.sql': '7c9e5a1a7f6490daa7ba574adc7741b95a56d6c1ce0ccd4a7ce1898456161b54', 'sql/phase2/10_timestamp_quality.sql': '397674eacdaef05f14ddd44c0aea8c4944cb3d6784ac6e982b271a1db5605084', 'sql/phase2/19_session_timeout_sensitivity.sql': 'aa4d13a137e5cbf2c67b917b85463b1866907271cf60e3cfdfa5222c82bd8ecc', 'sql/phase2/06_nested_schema.sql': 'e0ceb33271d8e1bad02be5cf4833d0ddd3b17096281d7d53eb0bcaca2ddf163a', 'sql/phase2/17_event_gap_analysis.sql': '6b2e89088ce913450d3500a3ae129d0b58a1a70dedfdc64762e349b93e1541d5', 'sql/phase2/03_dataset_schema.sql': '6a1a9d8e977d351d09548a8a5e6de5b00f298bba403f40262f44a505b1181e12', 'sql/phase2/09_daily_data_quality.sql': 'fcc2e74579cbd07b488dc021494a1107dc82184d46283ca69f3229991f7a5206', 'sql/phase2/21_daily_engagement_time.sql': '11aad08552316ccfb4b609bf11ae7eff060ddf06299153cc8bd24eb36d66691d', 'sql/phase2/20_daily_session_metrics.sql': 'dd2f107f61ff29aeae0a82a00fdb6ba0fece9a23829a3d6618799e0318501d38', 'sql/phase2/18_session_reconstruction.sql': '0eeee3c6e423f12fefb06d7fa1f1d28d6b60164ed8c2e88ec9cfc5859e33a0d4', 'sql/phase2/13_event_parameter_coverage.sql': '47cb4c99507d42cd1cdb93bfe602cae05081ad858200e7f9ec8375263ac3c6b4', 'sql/phase2/05_event_inventory.sql': '31beaf56e1afa99ec1cc01dfdb52ef252cf8a729e9b46af2e0a5d4d73de3487e', 'sql/phase2/12_cohort_eligibility.sql': 'd6324560b2966f5dedb01a5ed85c75b151cead462295699449bd00204fc014ac', 'sql/phase2/01_table_inventory.sql': 'cc77fcc2f140bd08322ba4c42c6db479123943eb6eb8ed4863c290ec7d1aa3f9', 'sql/phase2/16_activity_definition_comparison.sql': 'ea31054592f89a108b61cdd233d8aeabcf830fff233ebb09d2604ae9ad312325', 'sql/phase2/08_schema_consistency.sql': 'ea483f3252d14a0874b19292311a6adb2f22b58da841f8b94087707a93b991f5', 'sql/phase2/count_events_20180612.sql': '1cd5cadf4a6f7323190cafbc11107084f41894aa7bba0407ddb1afae6b12562e', 'data/processed/phase2/02_observation_period.csv': 'e0d8409c2be337ef980204de65878cc74bf7c493d783c4d4798fba0bd46b00ae', 'data/processed/phase2/04_dataset_overview.csv': '4fbe933ea515a8561bf09d8fffda7e39fafbbe754514bc65aa6ba2642ec73b36', 'data/processed/phase2/11_duplicate_candidates.csv': 'c8882c6ed9f8a65572354eed2d8977616cb46c962338d701958e404a42ca3278', 'data/processed/phase2/06_nested_schema.csv': '155d4ffc63bdfe04801b814ea1ba24a41b923defae8d578a4bd73f3c18e86a83', 'data/processed/phase2/19_session_timeout_sensitivity.csv': '020eec39cf4ede4bb3ef8f40bfc7179dd790c58df99cde31fe929d2da3daa769', 'data/processed/phase2/10_timestamp_quality.csv': '28ad02766066b18f8512072aef63e8fc6e8613c31dcd19259c0e728a29ec9b1a', 'data/processed/phase2/22_cohort_anchor_validation.csv': 'd326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541', 'data/processed/phase2/15_daily_product_metrics.csv': '23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc', 'unavailable:07_event_parameter_inventory_sample.csv': '0abdce35bc4bcee9b33627000b547cf4ce1807af3ecb8ee07ba854d2d9af6cf1', 'unavailable:14_numeric_parameter_quality.csv': '305ee8736daebd7e052fd2cabc9be34161da4d9b6eed5081906915e858b0d95a', 'unavailable:12_cohort_eligibility.csv': 'da87e94b2736d5910d7705ad5d3503180df73bebfbee67be4c0b651ebc27d6e9', 'unavailable:05_event_inventory.csv': '35009b6b174d49391824658233d4419195906d0217ad9d2a08f1de54bd102900', 'unavailable:13_event_parameter_coverage.csv': '6cf8242eb896bbc7e47f933e43df99fd95aca43010b50860a42cd9e5d632f105', 'data/processed/phase2/08_schema_consistency.csv': '6018341a0b540b4b442047ab358bb5a2c9eba472c1c02934ccbdf455251df012', 'data/processed/phase2/16_activity_definition_comparison.csv': 'd511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d', 'data/processed/phase2/01_table_inventory.csv': 'dfa23268a7863f007a48b0f48404b9ea6817ebd8d3c5677186bca55060c7a065', 'data/processed/phase2/17_event_gap_analysis.csv': 'fa232724e950e50dd0fbb589c4ebb97d32306579facd53bf3e8e9910fe025384', 'data/processed/phase2/18_session_reconstruction.csv': '23e39aacc151577b2c35ee994914597839d9a4684af8b46deb5e2d227a5fb18c', 'unavailable:20_daily_session_metrics.csv': 'e468acd6011a1c7d26d6293fcfa3cce426340c56f35307585db8a17dc63d894e', 'unavailable:21_daily_engagement_time.csv': '3dda2294c93fd9c9da2a9018ea54f5133d4eaaed7521bc433dee4392fc2f9675', 'data/processed/phase2/09_daily_data_quality.csv': 'f359f4d4daa9a17e7f2f28e3ebf60e544e42fc451a2d695f343af6f4a36492ad', 'data/processed/phase2/03_dataset_schema.csv': '88249ec5f5c78a7819cb226bb017dfc103d1f6049c85061503c68cbd675113e3'}
for path,digest in before.items():check('previous SQL/CSV immutable',hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest)
result={'assertions':sum(checks.values()),'synthetic_assertions':sum(v for k,v in checks.items() if k.startswith('synthetic')),'by_group':dict(checks),'fail':0,'expected_actual':results,
 'statistics':{'min':min(r['cohort_size'] for r in rows),'max':max(r['cohort_size'] for r in rows),'mean':statistics.mean(r['cohort_size'] for r in rows),'exact_median':statistics.median(r['cohort_size'] for r in rows),'d0_observed':sum(r['d0_observed_users'] for r in rows),'d0_engagement':sum(r['d0_engagement_users'] for r in rows),'d0_gameplay':sum(r['d0_gameplay_users'] for r in rows),'cohorts_with_d0_engagement_below_size':sum(r['d0_engagement_users']<r['cohort_size'] for r in rows),'cohorts_with_d0_gameplay_below_size':sum(r['d0_gameplay_users']<r['cohort_size'] for r in rows),'min_dates':[r['cohort_date'].isoformat() for r in rows if r['cohort_size']==50],'max_dates':[r['cohort_date'].isoformat() for r in rows if r['cohort_size']==949]}}
Path('PUBLIC_LOCAL_ARTIFACTS/phase26_step2_validation.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
```


## Step 3 — Classic exact-day D1/D7/D30 retention (2026-12-08)

**Completed; Phase2.6 In Progress. Step4 Retention Matrix has not started.** [SQL24](../sql/phase2/24_cohort_retention.sql), [cohort CSV24 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [local summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv). The Step1/2 sections above describe their historical checkpoints; the present section governs calculated retention. Substantive interpretation remains **Requires Validation**.

### Definition and preserved membership

Classic exact-day retention at N counts common-cohort members with at least one qualifying event on **cohort_date+N exactly**. It is not rolling, cumulative, on-or-after-N, continuous survival or a requirement to return on earlier horizons. An ID may miss D1 and return on D7; D6/D8 activity alone does not count for D7. No monotonicity constraint is imposed across horizons.

SQL24 copies SQL23's events, valid-ID/date filters, user-day aggregation and cohort assignment CTEs **verbatim**. Anchor C = earliest valid reported event_date across all event types in the complete available 2018-06-12–2018-10-03 sample. Reported timezone is unknown and not called UTC. LOGICAL_OR at ID×date grain prevents repeated emissions counting a member more than once per day. Common cohort membership is counted once per ID; E/G activity on D0 is not required for eligibility. No source deduplication, timestamp requirement or acquisition cohort split was introduced. O/E/G allowlists and NULL event-name behavior are unchanged.

O returns qualify through any recorded event; E returns require the existing19-event Engagement allowlist; G returns require the existing16-event Gameplay subset. All use the same cohort_size and maturity condition. The nested return sets imply G <= E <= O **within the same cohort/horizon**; they do not justify adding definitions together or equating O to active gameplay.

The full grid contains **114 cohorts ×3 horizons ×3 definitions =1,026 rows**, including absent-return cells. Target date = cohort_date+N. Mature means target_date <=2018-10-03; a mature cell with no return has retained_users=0 and retention_rate=0. An immature cell has both NULL (empty CSV numeric fields), never zero. There are **912 mature cells, including70 zero-return cells**, and **114 immature cells**. These are cohort×horizon×definition cells, not distinct cohorts or people. No user identifiers/individual histories are exported.

The join is from a unique full-grid key to exact_returns grouped uniquely by cohort_date/day_n. ID-day rows carry one cohort_date; each exact cohort age is unique per ID-day, so COUNTIF flags count distinct returning members without event multiplicity. Cohort membership itself is reduced by ID before COUNT(*) creates cohort_size. Join-cardinality logic, copied SQL23 grouping, composite-key tests, bounds/nesting and repeated-event synthetic models validate no double counting under this pipeline. Raw individual histories were not reprocessed locally; aggregates cannot independently prove identity stability.

### Two maturity scenarios and two estimands

**A — horizon_specific:** separately select every cohort mature for each N. Counts113/107/84 and denominators15,079/14,494/11,782 match CSV22 C and CSV23. This uses all available mature cohorts but changes the population between horizons.

| Definition | Day | Mature cohorts | Retained / eligible IDs | Weighted % | Mean cohort % | Weighted minus mean, pp |
| --- | --- | --- | --- | --- | --- | --- |
| Observed | 1 | 113 | 2382 / 15079 | 15.796804 | 13.966055 | 1.830749 |
| Observed | 7 | 107 | 1072 / 14494 | 7.396164 | 5.086440 | 2.309724 |
| Observed | 30 | 84 | 340 / 11782 | 2.885758 | 2.362144 | 0.523614 |
| Engagement | 1 | 113 | 1850 / 15079 | 12.268718 | 11.318370 | 0.950348 |
| Engagement | 7 | 107 | 868 / 14494 | 5.988685 | 4.343327 | 1.645358 |
| Engagement | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |
| Gameplay | 1 | 113 | 1835 / 15079 | 12.169242 | 11.188015 | 0.981227 |
| Gameplay | 7 | 107 | 866 / 14494 | 5.974886 | 4.329683 | 1.645204 |
| Gameplay | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |


**B — common_d30:** select the same **84 cohorts, 11,782 IDs**, anchor dates2018-06-12–2018-09-03 inclusive, for every N and definition. This holds membership constant when describing the three horizon values. It excludes later cohorts even where D1/D7 follow-up exists. The two scenarios overlap and must not be pooled as independent samples. D30 results are identical by construction.

| Definition | Day | Mature cohorts | Retained / eligible IDs | Weighted % | Mean cohort % | Weighted minus mean, pp |
| --- | --- | --- | --- | --- | --- | --- |
| Observed | 1 | 84 | 2024 / 11782 | 17.178747 | 15.057180 | 2.121567 |
| Observed | 7 | 84 | 955 / 11782 | 8.105585 | 5.381265 | 2.724320 |
| Observed | 30 | 84 | 340 / 11782 | 2.885758 | 2.362144 | 0.523614 |
| Engagement | 1 | 84 | 1546 / 11782 | 13.121711 | 12.101186 | 1.020525 |
| Engagement | 7 | 84 | 760 / 11782 | 6.450518 | 4.530137 | 1.920380 |
| Engagement | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |
| Gameplay | 1 | 84 | 1536 / 11782 | 13.036836 | 11.982233 | 1.054603 |
| Gameplay | 7 | 84 | 758 / 11782 | 6.433543 | 4.512756 | 1.920786 |
| Gameplay | 30 | 84 | 303 / 11782 | 2.571720 | 1.953696 | 0.618024 |


`weighted_retention = SUM(retained_users) / SUM(cohort_size)` gives each eligible ID equal denominator weight. `mean_cohort_retention = AVG(retention_rate)` gives each eligible daily cohort equal weight, including mature zero-return cohorts. They answer different questions; neither is a replacement for the other. The summary is computed **locally after cohort CSV validation**, without any extra BigQuery SELECT, and retains full floating-point precision. Percentages in tables are display formatting only. Across the18 summaries weighted retention exceeds the unweighted mean by **0.523614–2.724320 percentage points**; this reflects cohort-size weighting, not a causal explanation.

### Absolute O/E/G differences

Weighted-rate differences below use the same scenario, horizon and denominator. Positive O−E/O−G means a broader event return set counts more returning IDs; it is not incremental effect or lost users. Rates and gaps are not reported as churn, installation retention or causal effects.

| Scenario | Day | O minus E, pp | O minus G, pp | E minus G, pp |
| --- | --- | --- | --- | --- |
| horizon_specific | 1 | 3.528085 | 3.627562 | 0.099476 |
| horizon_specific | 7 | 1.407479 | 1.421278 | 0.013799 |
| horizon_specific | 30 | 0.314038 | 0.314038 | 0.000000 |
| common_d30 | 1 | 4.057036 | 4.141911 | 0.084875 |
| common_d30 | 7 | 1.655067 | 1.672042 | 0.016975 |
| common_d30 | 30 | 0.314038 | 0.314038 | 0.000000 |


Switching from horizon_specific to common_d30 changes weighted D1 O/E/G by **+1.381944/+0.852993/+0.867594 pp**, and D7 by **+0.709421/+0.461833/+0.458657 pp**; D30 is unchanged. This is population composition sensitivity, not a before/after improvement. Cohort-size weighting also changes mean-versus-weighted comparisons, as shown above. Horizon shapes alone do not establish causal mechanisms, representativeness or individual continuous survival.

### Validation and synthetic cases

**9,623 local assertions PASS;0 FAIL, including 14 synthetic assertions.** Counts include repeated per-cell checks and47 prior SQL/CSV fingerprints, not independent confirmations of measurement validity. All1,026 cohort sizes match CSV23. Full grid and keys, target-date/maturity arithmetic,113/107/84 mature cohorts and15,079/14,494/11,782 IDs, common84/11,782 population, mature-zero/immature-NULL semantics, bounds, G/E/O nesting, ratio-of-sums, weighted-mean identity and unweighted means reconcile. Summary key is scenario×definition×N,18 unique rows. D30 scenario outputs are identical.

| Check | Expected | Actual | Status |
| --- | --- | --- | --- |
| cohort rows | 1026 | 1026 | PASS |
| unique composite keys | 1026 | 1026 | PASS |
| full grid | True | True | PASS |
| Observed D1 mature cohorts | 113 | 113 | PASS |
| Observed D1 eligible IDs | 15079 | 15079 | PASS |
| Observed D7 mature cohorts | 107 | 107 | PASS |
| Observed D7 eligible IDs | 14494 | 14494 | PASS |
| Observed D30 mature cohorts | 84 | 84 | PASS |
| Observed D30 eligible IDs | 11782 | 11782 | PASS |
| Engagement D1 mature cohorts | 113 | 113 | PASS |
| Engagement D1 eligible IDs | 15079 | 15079 | PASS |
| Engagement D7 mature cohorts | 107 | 107 | PASS |
| Engagement D7 eligible IDs | 14494 | 14494 | PASS |
| Engagement D30 mature cohorts | 84 | 84 | PASS |
| Engagement D30 eligible IDs | 11782 | 11782 | PASS |
| Gameplay D1 mature cohorts | 113 | 113 | PASS |
| Gameplay D1 eligible IDs | 15079 | 15079 | PASS |
| Gameplay D7 mature cohorts | 107 | 107 | PASS |
| Gameplay D7 eligible IDs | 14494 | 14494 | PASS |
| Gameplay D30 mature cohorts | 84 | 84 | PASS |
| Gameplay D30 eligible IDs | 11782 | 11782 | PASS |
| summary rows | 18 | 18 | PASS |
| summary unique keys | 18 | 18 | PASS |
| common D30 Observed D1 cohort count | 84 | 84 | PASS |
| common D30 Observed D1 eligible IDs | 11782 | 11782 | PASS |
| common D30 Observed D7 cohort count | 84 | 84 | PASS |
| common D30 Observed D7 eligible IDs | 11782 | 11782 | PASS |
| common D30 Observed D30 cohort count | 84 | 84 | PASS |
| common D30 Observed D30 eligible IDs | 11782 | 11782 | PASS |
| common D30 Engagement D1 cohort count | 84 | 84 | PASS |
| common D30 Engagement D1 eligible IDs | 11782 | 11782 | PASS |
| common D30 Engagement D7 cohort count | 84 | 84 | PASS |
| common D30 Engagement D7 eligible IDs | 11782 | 11782 | PASS |
| common D30 Engagement D30 cohort count | 84 | 84 | PASS |
| common D30 Engagement D30 eligible IDs | 11782 | 11782 | PASS |
| common D30 Gameplay D1 cohort count | 84 | 84 | PASS |
| common D30 Gameplay D1 eligible IDs | 11782 | 11782 | PASS |
| common D30 Gameplay D7 cohort count | 84 | 84 | PASS |
| common D30 Gameplay D7 eligible IDs | 11782 | 11782 | PASS |
| common D30 Gameplay D30 cohort count | 84 | 84 | PASS |
| common D30 Gameplay D30 eligible IDs | 11782 | 11782 | PASS |


Synthetic models cover repeated emissions/returns (one member counted once), missed D1 followed by D7 return, D6/D8 excluded from D7, mature zero, immature NULL, exact D30 cutoff and day after it, E/G returns without E/G D0, unequal cohort sizes and no monotonicity requirement. In the unequal-size example one of1 and one of3 return: weighted=2/4=0.5 versus unweighted=(1+1/3)/2=2/3. All14 assertions pass. The model uses independent set-based histories; it is a local logic test, not a second warehouse execution.

```json
{
  "schema": 1026,
  "types": 1026,
  "expected/actual": 41,
  "key nulls": 1026,
  "cohort sizes CSV23": 1026,
  "target and maturity": 2052,
  "mature counts": 912,
  "mature rates": 912,
  "rate formula": 912,
  "mature zero": 70,
  "immature nulls": 114,
  "G E O nesting": 304,
  "CSV22 maturity": 9,
  "summary reconciliation": 18,
  "weighted ratio of sums": 18,
  "weighted mean identity": 18,
  "unweighted formula": 18,
  "summary bounds": 18,
  "summary nesting": 6,
  "shared denominators": 6,
  "D30 scenarios identical": 3,
  "SQL23 preserved verbatim": 1,
  "SQL contract": 7,
  "aggregate privacy": 1,
  "synthetic repeated events": 1,
  "synthetic skip D1 return D7": 1,
  "synthetic D6 D8 not D7": 1,
  "synthetic E G without D0": 1,
  "synthetic mature zero": 1,
  "synthetic immature null": 1,
  "synthetic exact D30": 1,
  "synthetic after D30 boundary": 1,
  "synthetic no monotonicity assumption": 1,
  "synthetic unequal sizes weighted": 1,
  "synthetic unequal sizes mean": 1,
  "synthetic unequal estimands differ": 1,
  "synthetic repeated return counted once": 1,
  "synthetic same members all definitions": 1,
  "previous SQL CSV immutable": 47,
  "summary CSV roundtrip": 18
}
```

### Power BI contract and filter context

Cohort CSV grain/key: **cohort_date ×day_n ×activity_definition**,1,026 rows. Summary grain/key: **maturity_scenario ×activity_definition ×day_n**,18 rows. No PowerBI artifact, DAX execution or matrix visualization is created in this step.

| Field | BigQuery/local type → Power BI | Handling |
|---|---|---|
| cohort_date, target_date | DATE → Date | Reported-calendar anchor/target, not UTC. Use separate date roles or an explicitly activated target-date relationship. |
| day_n | INT64 → Whole Number | Exactly1/7/30; select a single horizon for an interpretable aggregate rate. |
| activity_definition | STRING → Text | O/E/G overlapping return sets; select one, do not add them. |
| cohort_size | INT64 → Whole Number | Common membership denominator repeated across9 rows per cohort. SUM only within one horizon/definition and the eligible cohort filter. |
| is_mature | BOOL → Boolean | Eligibility, not returned status; exclude FALSE from both numerator and denominator. |
| retained_users | nullable INT64 → Whole Number | Mature0 is measured no recorded exact-day return; immature blank is unavailable. Additive across disjoint cohorts only for a fixed horizon/definition. |
| retention_rate | nullable FLOAT64 → Decimal/Percentage | Nonadditive. Recompute weighted rate from eligible sums; AVG is explicitly mean cohort retention. Keep immature BLANK, never blanket COALESCE to0. |
| maturity_scenario | local text → Text | horizon_specific/common_d30; overlapping populations, never pooled. |
| mature_cohort_count | local integer → Whole Number | Count of selected cohorts; repeated across definitions/horizons, not additive across summary rows. |
| eligible_users | local integer → Whole Number | Summary denominator in the row's scenario/horizon; repeated populations, not a global count across rows. |
| summary retained_users | local integer → Whole Number | Matching row numerator, not additive across scenarios/definitions/horizons. |
| weighted_retention, mean_cohort_retention | local float → Decimal/Percentage | Distinct nonadditive estimands; summary snapshot cannot be recomputed for arbitrary cohort-date filters without cohort CSV. |

A cohort-date filter selects entry cohorts; a target-date filter selects scheduled return dates and therefore changes cohort eligibility/composition in the selected horizon. Document which role is active. For common_d30, apply the same cutoff2018-09-03 across all horizons before aggregating. Always apply is_mature to both sums; SUM(retained_users) ignoring NULL while summing all cohort_size would bias the denominator. A filter context containing multiple definitions/horizons/scenarios repeats members and does not define a single retention measure. Future matrix visuals must not sum repeated denominators or average percentages without declaring cohort weighting. That work remains Step4 and was not started.

The summary file is a frozen18-row view for the full selected populations. It has no cohort_date key and cannot respond to arbitrary date slicing; use the cohort-level fact for recalculation. Do not join the summary to cohort rows and SUM replicated summary values or directly join fact-to-fact with CSV23/20. Rates are not additive over dates or horizons; weighted aggregate rates require their own matched numerator/denominator.

### Execution receipt and limitations

Existing BigQuery infrastructure/safety controls unchanged: explicit opt-in, same-text mandatory Dry Run, SELECT gate, constant bounded suffix,1 GiB cap, cache disabled and fail-closed intent log. **One successful Dry Run and exactly one real analytical SELECT.** No additional warehouse query for summary or validation.

- Dry Run and actual processed: **343,889,198 bytes (0.320271773 GiB)**.
- Billed volume: **343,932,928 bytes**, not a monetary-charge assertion.
- Job `REDACTED_EXECUTION_ID`; completion logged2026-12-08 08:55:49 UTC /10:55:49 Asia/Nicosia.
- Aggregate-only cohort export through existing export_results to /tmp; local summary from validated CSV; both validated/copied to requested paths.

```jsonl
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "24_cohort_retention.sql", "estimated_bytes": 343889198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "24_cohort_retention.sql", "estimated_bytes": 343889198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "execution_submitting"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "24_cohort_retention.sql", "estimated_bytes": 343889198, "actual_bytes_processed": 343889198, "actual_bytes_billed": 343932928, "job_id": "REDACTED_EXECUTION_ID", "status": "execution_succeeded"}
```

**Requires Validation** remains for substantive meaning: retained recorded sample events, unknown selection/obfuscation, fixed50,000 rows/day, incomplete capture, unstable identity possibilities, unknown reported timezone, left truncation and right censoring prevent installation-retention, population, churn or causal interpretations. A mature zero means no qualifying recorded event exactly on that day, not permanent departure. First-day membership is observation-boundary affected. No confidence intervals/population extrapolation or source cleaning was introduced. Step4 Retention Matrix remains unstarted; previous SQL/CSV, Phase1, infrastructure, dependencies, billing/cloud settings unchanged; no PowerBI files or commit/push.

Final verification: **22 existing mock safety-control tests PASS**. The documented Step3 local program reproduces all9,623 assertions and a byte-identical summary CSV. All relative file links in the four updated documents resolve; Step3 evidence fingerprints match; prior report finding blocks F01–F43 remain verbatim; git diff --check passes. These safety/document checks are separate from the9,623 analytical assertions. Only the seven requested files were added/modified.

### Step3 evidence fingerprints

- `sql/phase2/24_cohort_retention.sql`: `52f5afe4d71986dc6c4f23ce4a2b695944fd5bbaa3c44ddb284642da8764580e`
- `unavailable:24_cohort_retention.csv`: `cb55a7effb7207fb54ee5f5f872584db1a53d3a7ff223558c61382b4bd750362`
- `data/processed/phase2/24_cohort_retention_summary.csv`: `11b8015510ad485fb1ae056dc6ca35d79688a8bd2ac00d627958f892cc321ec8`
- `sql/phase2/22_cohort_anchor_validation.sql`: `4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f`
- `data/processed/phase2/22_cohort_anchor_validation.csv`: `d326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541`
- `sql/phase2/23_cohort_construction.sql`: `6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49`
- `data/processed/phase2/23_cohort_construction.csv`: `5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93`

### Step3 reproducible local validation and summary generation

Run from repository root with existing .venv; writes only /tmp. No queries are submitted.

```python
import csv,json,math,hashlib,statistics
from pathlib import Path
from datetime import date,timedelta
from collections import Counter,defaultdict
csv.field_size_limit(10_000_000);base=Path('data/processed/phase2');checks=Counter();reconciliations=[]
def ck(group,condition):
 checks[group]+=1
 assert condition,(group,checks[group])
def expected(name,e,a):
 ck('expected/actual',e==a);reconciliations.append([name,e,a,'PASS'])
def read(n):return list(csv.DictReader(next(base.glob(n+'_*')).open()))
rows=list(csv.DictReader((base/'24_cohort_retention.csv').open()))
for r in rows:
 ck('schema',set(r)==set('cohort_date day_n target_date activity_definition cohort_size is_mature retained_users retention_rate'.split()))
 r['cohort_date']=date.fromisoformat(r['cohort_date']);r['target_date']=date.fromisoformat(r['target_date'])
 for k in ['day_n','cohort_size']:r[k]=int(r[k])
 ck('types',r['is_mature'] in ['True','False']);r['is_mature']=r['is_mature']=='True'
 r['retained_users']=None if r['retained_users']=='' else int(r['retained_users'])
 r['retention_rate']=None if r['retention_rate']=='' else float(r['retention_rate'])
start=date(2018,6,12);end=date(2018,10,3);defs=['Observed','Engagement','Gameplay'];horizons=[1,7,30]
p23={date.fromisoformat(x['cohort_date']):x for x in read('23')};p22={k:json.loads(v) for k,v in read('22')[0].items()}
expected('cohort rows',1026,len(rows));expected('unique composite keys',1026,len({(r['cohort_date'],r['day_n'],r['activity_definition']) for r in rows}))
expected('full grid',True,{(r['cohort_date'],r['day_n'],r['activity_definition']) for r in rows}=={(d,n,a) for d in p23 for n in horizons for a in defs})
for r in rows:
 ck('key nulls',all(r[k] is not None for k in ['cohort_date','day_n','activity_definition']))
 ck('cohort sizes CSV23',r['cohort_size']==int(p23[r['cohort_date']]['cohort_size']))
 ck('target and maturity',r['target_date']==r['cohort_date']+timedelta(days=r['day_n']))
 ck('target and maturity',r['is_mature']==(r['target_date']<=end)==(int(p23[r['cohort_date']]['available_followup_days'])>=r['day_n']))
 if r['is_mature']:
  ck('mature counts',r['retained_users'] is not None and 0<=r['retained_users']<=r['cohort_size'])
  ck('mature rates',r['retention_rate'] is not None and 0<=r['retention_rate']<=1)
  ck('rate formula',math.isclose(r['retention_rate'],r['retained_users']/r['cohort_size'],abs_tol=1e-14))
  if r['retained_users']==0:ck('mature zero',r['retention_rate']==0)
 else:ck('immature nulls',r['retained_users'] is None and r['retention_rate'] is None)
for d in p23:
 for n in horizons:
  group={r['activity_definition']:r for r in rows if r['cohort_date']==d and r['day_n']==n}
  if group['Observed']['is_mature']:
   ck('G E O nesting',group['Gameplay']['retained_users']<=group['Engagement']['retained_users']<=group['Observed']['retained_users'])
for a in defs:
 for n,c,u in [(1,113,15079),(7,107,14494),(30,84,11782)]:
  group=[r for r in rows if r['activity_definition']==a and r['day_n']==n and r['is_mature']]
  expected(f'{a} D{n} mature cohorts',c,len(group));expected(f'{a} D{n} eligible IDs',u,sum(r['cohort_size'] for r in group))
  old=next(x for x in p22['maturity'] if x['anchor']=='C' and x['day_n']==n)
  ck('CSV22 maturity',old['mature_ids']==sum(r['cohort_size'] for r in group) and old['mature_cohort_dates']==len(group))
# Export summary only AFTER cohort-level checks. No cloud requests.
summary=[]
for scenario in ['horizon_specific','common_d30']:
 for a in defs:
  for n in horizons:
   subset=[r for r in rows if r['activity_definition']==a and r['day_n']==n and r['is_mature'] and (scenario=='horizon_specific' or r['cohort_date']+timedelta(days=30)<=end)]
   den=sum(r['cohort_size'] for r in subset);num=sum(r['retained_users'] for r in subset)
   summary.append({'maturity_scenario':scenario,'activity_definition':a,'day_n':n,'mature_cohort_count':len(subset),'eligible_users':den,'retained_users':num,'weighted_retention':num/den,'mean_cohort_retention':statistics.mean(r['retention_rate'] for r in subset)})
expected('summary rows',18,len(summary));expected('summary unique keys',18,len({(r['maturity_scenario'],r['activity_definition'],r['day_n']) for r in summary}))
for s in summary:
 subset=[r for r in rows if r['activity_definition']==s['activity_definition'] and r['day_n']==s['day_n'] and r['is_mature'] and (s['maturity_scenario']=='horizon_specific' or r['cohort_date']<=date(2018,9,3))]
 ck('summary reconciliation',s['retained_users']==sum(r['retained_users'] for r in subset) and s['eligible_users']==sum(r['cohort_size'] for r in subset))
 ck('weighted ratio of sums',s['weighted_retention']==s['retained_users']/s['eligible_users'])
 ck('weighted mean identity',math.isclose(s['weighted_retention'],sum(r['retention_rate']*r['cohort_size'] for r in subset)/s['eligible_users'],abs_tol=1e-14))
 ck('unweighted formula',math.isclose(s['mean_cohort_retention'],sum(r['retention_rate'] for r in subset)/len(subset),abs_tol=1e-14))
 ck('summary bounds',0<=s['mean_cohort_retention']<=1 and 0<=s['weighted_retention']<=1)
 if s['maturity_scenario']=='common_d30':
  expected(f"common D30 {s['activity_definition']} D{s['day_n']} cohort count",84,s['mature_cohort_count']);expected(f"common D30 {s['activity_definition']} D{s['day_n']} eligible IDs",11782,s['eligible_users'])
for scenario in ['horizon_specific','common_d30']:
 for n in horizons:
  g={s['activity_definition']:s for s in summary if s['maturity_scenario']==scenario and s['day_n']==n}
  ck('summary nesting',g['Gameplay']['retained_users']<=g['Engagement']['retained_users']<=g['Observed']['retained_users'])
  ck('shared denominators',len({s['eligible_users'] for s in g.values()})==1)
for a in defs:ck('D30 scenarios identical',next(s for s in summary if (s['maturity_scenario'],s['activity_definition'],s['day_n'])==('horizon_specific',a,30))|{'maturity_scenario':'common_d30'}==next(s for s in summary if (s['maturity_scenario'],s['activity_definition'],s['day_n'])==('common_d30',a,30)))
s23=Path('sql/phase2/23_cohort_construction.sql').read_text();s24=Path('sql/phase2/24_cohort_retention.sql').read_text()
prefix=s23[s23.index('WITH events AS'):s23.index('), aged_user_days AS')];ck('SQL23 preserved verbatim',prefix in s24)
for t in ['GROUP BY user_pseudo_id','GROUP BY cohort_date, day_n',"CROSS JOIN UNNEST([1, 7, 30])",'LEFT JOIN exact_returns','IF(g.is_mature','COALESCE(CASE','IN (1, 7, 30)']:ck('SQL contract',t in s24)
ck('aggregate privacy','user_pseudo_id' not in rows[0] and 'user_pseudo_id' not in summary[0])
# Independent set model, exact target-day lookup; no D0 E/G condition.
def model(events):
 byid=defaultdict(set)
 for uid,day,activity in events:byid[uid].add((day,activity))
 anchors={u:min(d for d,a in ev) for u,ev in byid.items()}
 out={}
 for day in set(anchors.values()):
  members={u for u,d in anchors.items() if d==day}
  for n in horizons:
   target=day+timedelta(days=n)
   for activity in defs:
    count=None if target>end else sum(any(d==target and (activity=='Observed' or a==activity or (activity=='Engagement' and a=='Gameplay')) for d,a in byid[u]) for u in members)
    out[day,n,activity]=(len(members),count,None if count is None else count/len(members))
 return out
D=start
cases=[('u',D,'Observed'),('u',D+timedelta(days=7),'Gameplay'),('v',D,'Observed'),('v',D+timedelta(days=6),'Gameplay'),('v',D+timedelta(days=8),'Gameplay')]
m=model(cases)
ck('synthetic repeated events',m==model(cases+cases))
ck('synthetic skip D1 return D7',m[D,1,'Observed'][1]==0 and m[D,7,'Observed'][1]==1)
ck('synthetic D6 D8 not D7',m[D,7,'Observed'][1]==1)
ck('synthetic E G without D0',m[D,7,'Engagement'][1]==m[D,7,'Gameplay'][1]==1)
ck('synthetic mature zero',m[D,30,'Observed']==(2,0,0))
last=model([('last',end,'Observed')]);ck('synthetic immature null',all(v==(1,None,None) for v in last.values()))
cutoff=end-timedelta(days=30)
bound=model([('b',cutoff,'Observed'),('b',end,'Gameplay')]);ck('synthetic exact D30',bound[cutoff,30,'Observed']==(1,1,1))
late=cutoff+timedelta(days=1);ck('synthetic after D30 boundary',model([('b',late,'Observed')])[late,30,'Observed']==(1,None,None))
ck('synthetic no monotonicity assumption',m[D,1,'Observed'][2]<m[D,7,'Observed'][2])
# Unequal cohorts: one retained of 1 vs one retained of 3 => pooled .5 vs mean 2/3.
u=[('a',D,'Observed'),('a',D+timedelta(days=1),'Observed')]
D2=D+timedelta(days=2)
u += [(str(i),D2,'Observed') for i in range(3)]+[('0',D2+timedelta(days=1),'Observed')]
mm=model(u);vv=[mm[d,1,'Observed'] for d in [D,D2]]
ck('synthetic unequal sizes weighted',sum(x[1] for x in vv)/sum(x[0] for x in vv)==.5)
ck('synthetic unequal sizes mean',math.isclose(statistics.mean(x[2] for x in vv),2/3))
ck('synthetic unequal estimands differ',statistics.mean(x[2] for x in vv)!=.5)
# Mature absent return group uses zero, immature uses null; no flattening inflation.
ck('synthetic repeated return counted once',model([('u',D,'Observed')]+[('u',D+timedelta(days=1),'Gameplay')]*5)[D,1,'Gameplay'][1]==1)
ck('synthetic same members all definitions',len({m[D,7,a][0] for a in defs})==1)
for path,digest in {'sql/phase2/07_event_parameter_inventory_sample.sql': '3864d073dff997a2e6232212019d0fa2c101b002e90b20d91d1c4b8324a3aa10', 'sql/phase2/14_numeric_parameter_quality.sql': '46e6c1bfd253f1fe107c752a5a4f27d19e325675550887f068f5ca24122da78e', 'sql/phase2/22_cohort_anchor_validation.sql': '4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f', 'sql/phase2/15_daily_product_metrics.sql': '9276975aca5ae4132fc07c0fa0f9c284bdc0d45644fdfec44fba37728b4d28ee', 'sql/phase2/11_duplicate_candidates.sql': '2715c528149ea078ea5890f7bd1d18d1ab1b78b13c0d9eb097a8eaff2efa88b9', 'sql/phase2/04_dataset_overview.sql': '2ab2b324bc19eeb4d3cf55b2b3e64cead49f812ce87484be274bad655645b8c1', 'sql/phase2/02_observation_period.sql': '7c9e5a1a7f6490daa7ba574adc7741b95a56d6c1ce0ccd4a7ce1898456161b54', 'sql/phase2/10_timestamp_quality.sql': '397674eacdaef05f14ddd44c0aea8c4944cb3d6784ac6e982b271a1db5605084', 'sql/phase2/19_session_timeout_sensitivity.sql': 'aa4d13a137e5cbf2c67b917b85463b1866907271cf60e3cfdfa5222c82bd8ecc', 'sql/phase2/06_nested_schema.sql': 'e0ceb33271d8e1bad02be5cf4833d0ddd3b17096281d7d53eb0bcaca2ddf163a', 'sql/phase2/17_event_gap_analysis.sql': '6b2e89088ce913450d3500a3ae129d0b58a1a70dedfdc64762e349b93e1541d5', 'sql/phase2/23_cohort_construction.sql': '6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49', 'sql/phase2/03_dataset_schema.sql': '6a1a9d8e977d351d09548a8a5e6de5b00f298bba403f40262f44a505b1181e12', 'sql/phase2/09_daily_data_quality.sql': 'fcc2e74579cbd07b488dc021494a1107dc82184d46283ca69f3229991f7a5206', 'sql/phase2/21_daily_engagement_time.sql': '11aad08552316ccfb4b609bf11ae7eff060ddf06299153cc8bd24eb36d66691d', 'sql/phase2/20_daily_session_metrics.sql': 'dd2f107f61ff29aeae0a82a00fdb6ba0fece9a23829a3d6618799e0318501d38', 'sql/phase2/18_session_reconstruction.sql': '0eeee3c6e423f12fefb06d7fa1f1d28d6b60164ed8c2e88ec9cfc5859e33a0d4', 'sql/phase2/13_event_parameter_coverage.sql': '47cb4c99507d42cd1cdb93bfe602cae05081ad858200e7f9ec8375263ac3c6b4', 'sql/phase2/05_event_inventory.sql': '31beaf56e1afa99ec1cc01dfdb52ef252cf8a729e9b46af2e0a5d4d73de3487e', 'sql/phase2/12_cohort_eligibility.sql': 'd6324560b2966f5dedb01a5ed85c75b151cead462295699449bd00204fc014ac', 'sql/phase2/01_table_inventory.sql': 'cc77fcc2f140bd08322ba4c42c6db479123943eb6eb8ed4863c290ec7d1aa3f9', 'sql/phase2/16_activity_definition_comparison.sql': 'ea31054592f89a108b61cdd233d8aeabcf830fff233ebb09d2604ae9ad312325', 'sql/phase2/08_schema_consistency.sql': 'ea483f3252d14a0874b19292311a6adb2f22b58da841f8b94087707a93b991f5', 'sql/phase2/count_events_20180612.sql': '1cd5cadf4a6f7323190cafbc11107084f41894aa7bba0407ddb1afae6b12562e', 'data/processed/phase2/02_observation_period.csv': 'e0d8409c2be337ef980204de65878cc74bf7c493d783c4d4798fba0bd46b00ae', 'data/processed/phase2/04_dataset_overview.csv': '4fbe933ea515a8561bf09d8fffda7e39fafbbe754514bc65aa6ba2642ec73b36', 'data/processed/phase2/11_duplicate_candidates.csv': 'c8882c6ed9f8a65572354eed2d8977616cb46c962338d701958e404a42ca3278', 'data/processed/phase2/06_nested_schema.csv': '155d4ffc63bdfe04801b814ea1ba24a41b923defae8d578a4bd73f3c18e86a83', 'data/processed/phase2/19_session_timeout_sensitivity.csv': '020eec39cf4ede4bb3ef8f40bfc7179dd790c58df99cde31fe929d2da3daa769', 'data/processed/phase2/10_timestamp_quality.csv': '28ad02766066b18f8512072aef63e8fc6e8613c31dcd19259c0e728a29ec9b1a', 'data/processed/phase2/22_cohort_anchor_validation.csv': 'd326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541', 'data/processed/phase2/15_daily_product_metrics.csv': '23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc', 'unavailable:07_event_parameter_inventory_sample.csv': '0abdce35bc4bcee9b33627000b547cf4ce1807af3ecb8ee07ba854d2d9af6cf1', 'unavailable:14_numeric_parameter_quality.csv': '305ee8736daebd7e052fd2cabc9be34161da4d9b6eed5081906915e858b0d95a', 'unavailable:12_cohort_eligibility.csv': 'da87e94b2736d5910d7705ad5d3503180df73bebfbee67be4c0b651ebc27d6e9', 'unavailable:05_event_inventory.csv': '35009b6b174d49391824658233d4419195906d0217ad9d2a08f1de54bd102900', 'unavailable:13_event_parameter_coverage.csv': '6cf8242eb896bbc7e47f933e43df99fd95aca43010b50860a42cd9e5d632f105', 'data/processed/phase2/08_schema_consistency.csv': '6018341a0b540b4b442047ab358bb5a2c9eba472c1c02934ccbdf455251df012', 'data/processed/phase2/16_activity_definition_comparison.csv': 'd511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d', 'data/processed/phase2/01_table_inventory.csv': 'dfa23268a7863f007a48b0f48404b9ea6817ebd8d3c5677186bca55060c7a065', 'data/processed/phase2/17_event_gap_analysis.csv': 'fa232724e950e50dd0fbb589c4ebb97d32306579facd53bf3e8e9910fe025384', 'data/processed/phase2/18_session_reconstruction.csv': '23e39aacc151577b2c35ee994914597839d9a4684af8b46deb5e2d227a5fb18c', 'unavailable:20_daily_session_metrics.csv': 'e468acd6011a1c7d26d6293fcfa3cce426340c56f35307585db8a17dc63d894e', 'unavailable:21_daily_engagement_time.csv': '3dda2294c93fd9c9da2a9018ea54f5133d4eaaed7521bc433dee4392fc2f9675', 'data/processed/phase2/23_cohort_construction.csv': '5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93', 'data/processed/phase2/09_daily_data_quality.csv': 'f359f4d4daa9a17e7f2f28e3ebf60e544e42fc451a2d695f343af6f4a36492ad', 'data/processed/phase2/03_dataset_schema.csv': '88249ec5f5c78a7819cb226bb017dfc103d1f6049c85061503c68cbd675113e3'}.items():ck('previous SQL CSV immutable',hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest)
with open('PUBLIC_LOCAL_ARTIFACTS/24_cohort_retention_summary.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
# Read-back verifies durable summary serialization.
for raw,s in zip(csv.DictReader(open('PUBLIC_LOCAL_ARTIFACTS/24_cohort_retention_summary.csv')),summary):
 ck('summary CSV roundtrip',all(raw[k]==str(value) for k,value in s.items()))
result={'assertions':sum(checks.values()),'synthetic_assertions':sum(v for k,v in checks.items() if k.startswith('synthetic')),'groups':dict(checks),'fail':0,'expected_actual':reconciliations,'mature_zero_rows':sum(r['is_mature'] and r['retained_users']==0 for r in rows),'immature_rows':sum(not r['is_mature'] for r in rows)}
Path('PUBLIC_LOCAL_ARTIFACTS/step3_validation.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2));print('SUMMARY');print(Path('PUBLIC_LOCAL_ARTIFACTS/24_cohort_retention_summary.csv').read_text())
```


## Step 4 — Daily retention matrix D0–D30 (2026-12-08)

**Completed; Phase2.6 In Progress. Step5 Retention Sensitivity Analysis has not started.** [SQL25](../sql/phase2/25_retention_matrix.sql), [long matrix CSV25 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [local curve summary CSV25](../data/processed/phase2/25_retention_curve_summary.csv). SQL/CSV23,24 and relevant Phase2 documentation were used; Phase1 was not reread. Earlier sections/findings retain their dated scope; this section governs D0–D30.

### Preserved contract and output

Compared with SQL24, executable SQL changes **only** the exact-age filter to BETWEEN0 AND30 and the horizon grid to UNNEST(GENERATE_ARRAY(0,30)). Events, ID/date filters, user-day LOGICAL_OR, O/E/G allowlists, First Observed Activity anchor, common O-based membership, reported calendar,2018-06-12–2018-10-03 window, exact-day counting and maturity/NULL/zero logic are preserved. No E/G D0 condition enters denominators, no ID normalization/deduplication/timestamp filtering or per-activity acquisition cohort is introduced.

**D0 is Day-zero Activity Coverage**, not a return after cohort entry. O D0=100% by construction. E/G D0 remain their observed coverage with the same O-based denominator; they are not normalized to100%. A member with only technical activity on D0 may still return with qualifying E/G later. Missing recorded activity on any mature age does not establish permanent departure; local rises are not causal effects. Exact-day ageN means target_date=cohort_date+N, not on/afterN or uninterrupted activity.

Matrix: **114 dates ×31 ages ×3 definitions =10,602 rows ×8 columns**, key(cohort_date,day_n,activity_definition). There are **9,207 mature cells and1,395 immature cells**. Every immature retained_users/rate is NULL; every mature absent return is0/0.0. **896 mature zero-return cells are retained.** Age31 may be observed in raw histories but is outside the matrix; it never creates an extra horizon. Export contains only aggregates.

Summary: **186 rows ×8 columns**, key(maturity_scenario,activity_definition,day_n), locally generated only after matrix validation. horizon_specific uses114−N mature cohorts and matched eligible IDs. common_d30 always uses the same84 cohorts through2018-09-03 and11,782 IDs for every age/definition. The two populations overlap and cannot be summed as independent populations. Weighted=SUM(retained)/SUM(cohort_size); mean_cohort_retention=AVG(mature cell rates), including mature zeros. These rates are nonadditive and retain full floating-point precision in CSV.

### Full daily weighted curves

Scenario A — horizon-specific:

| Day | Mature cohorts | Eligible IDs | O weighted % | E weighted % | G weighted % |
| --- | --- | --- | --- | --- | --- |
| 0 | 114 | 15175 | 100.000000 | 74.952224 | 73.937397 |
| 1 | 113 | 15079 | 15.796804 | 12.268718 | 12.169242 |
| 2 | 112 | 14983 | 10.218247 | 8.896750 | 8.843356 |
| 3 | 111 | 14900 | 8.536913 | 7.322148 | 7.275168 |
| 4 | 110 | 14816 | 7.370410 | 6.344492 | 6.290497 |
| 5 | 109 | 14715 | 6.965681 | 5.912334 | 5.878355 |
| 6 | 108 | 14606 | 6.949199 | 5.518280 | 5.511434 |
| 7 | 107 | 14494 | 7.396164 | 5.988685 | 5.974886 |
| 8 | 106 | 14393 | 6.058501 | 4.960745 | 4.946849 |
| 9 | 105 | 14313 | 4.653113 | 3.933487 | 3.905540 |
| 10 | 104 | 14211 | 5.347970 | 4.200971 | 4.165787 |
| 11 | 103 | 14087 | 4.564492 | 3.826223 | 3.804927 |
| 12 | 102 | 13969 | 5.941728 | 4.502828 | 4.481352 |
| 13 | 101 | 13858 | 6.342907 | 4.748160 | 4.740944 |
| 14 | 100 | 13791 | 5.155536 | 4.314408 | 4.299906 |
| 15 | 99 | 13682 | 4.370706 | 3.647128 | 3.639819 |
| 16 | 98 | 13587 | 4.813425 | 3.996467 | 3.974387 |
| 17 | 97 | 13485 | 4.145347 | 3.537264 | 3.537264 |
| 18 | 96 | 13386 | 4.579411 | 3.682952 | 3.682952 |
| 19 | 95 | 13240 | 4.116314 | 3.474320 | 3.459215 |
| 20 | 94 | 13159 | 3.518504 | 3.146136 | 3.138536 |
| 21 | 93 | 13048 | 3.540773 | 3.149908 | 3.126916 |
| 22 | 92 | 12913 | 3.601022 | 3.275769 | 3.244792 |
| 23 | 91 | 12795 | 3.345057 | 3.001172 | 2.985541 |
| 24 | 90 | 12638 | 3.244184 | 3.006805 | 2.990980 |
| 25 | 89 | 12524 | 3.297668 | 2.978282 | 2.946343 |
| 26 | 88 | 12368 | 3.161384 | 2.829884 | 2.813713 |
| 27 | 87 | 12244 | 3.095394 | 2.793205 | 2.776870 |
| 28 | 86 | 12110 | 3.468208 | 3.137903 | 3.129645 |
| 29 | 85 | 11956 | 3.144865 | 2.793576 | 2.776848 |
| 30 | 84 | 11782 | 2.885758 | 2.571720 | 2.571720 |


Scenario B — common D30-mature population (primary basis for age dynamics):

| Day | Mature cohorts | Eligible IDs | O weighted % | E weighted % | G weighted % |
| --- | --- | --- | --- | --- | --- |
| 0 | 84 | 11782 | 100.000000 | 72.704125 | 71.804447 |
| 1 | 84 | 11782 | 17.178747 | 13.121711 | 13.036836 |
| 2 | 84 | 11782 | 10.583942 | 9.149550 | 9.098625 |
| 3 | 84 | 11782 | 9.191988 | 7.893397 | 7.842472 |
| 4 | 84 | 11782 | 7.740621 | 6.654218 | 6.611781 |
| 5 | 84 | 11782 | 7.723646 | 6.543880 | 6.509930 |
| 6 | 84 | 11782 | 7.664234 | 6.009167 | 6.000679 |
| 7 | 84 | 11782 | 8.105585 | 6.450518 | 6.433543 |
| 8 | 84 | 11782 | 6.611781 | 5.347140 | 5.338652 |
| 9 | 84 | 11782 | 4.897301 | 4.133424 | 4.107961 |
| 10 | 84 | 11782 | 6.034629 | 4.710575 | 4.668138 |
| 11 | 84 | 11782 | 4.914276 | 4.099474 | 4.090986 |
| 12 | 84 | 11782 | 6.442030 | 4.795451 | 4.769988 |
| 13 | 84 | 11782 | 6.840944 | 5.050076 | 5.041589 |
| 14 | 84 | 11782 | 5.347140 | 4.447462 | 4.430487 |
| 15 | 84 | 11782 | 4.617213 | 3.836361 | 3.827873 |
| 16 | 84 | 11782 | 5.033101 | 4.209812 | 4.184349 |
| 17 | 84 | 11782 | 4.252249 | 3.615685 | 3.615685 |
| 18 | 84 | 11782 | 4.812426 | 3.844848 | 3.844848 |
| 19 | 84 | 11782 | 4.150399 | 3.479885 | 3.471397 |
| 20 | 84 | 11782 | 3.598710 | 3.242234 | 3.233746 |
| 21 | 84 | 11782 | 3.547785 | 3.182821 | 3.157359 |
| 22 | 84 | 11782 | 3.649635 | 3.369547 | 3.335597 |
| 23 | 84 | 11782 | 3.411984 | 3.063996 | 3.047021 |
| 24 | 84 | 11782 | 3.428959 | 3.191309 | 3.174334 |
| 25 | 84 | 11782 | 3.471397 | 3.140384 | 3.106434 |
| 26 | 84 | 11782 | 3.259209 | 2.919708 | 2.902733 |
| 27 | 84 | 11782 | 3.208284 | 2.894245 | 2.877270 |
| 28 | 84 | 11782 | 3.547785 | 3.208284 | 3.199796 |
| 29 | 84 | 11782 | 3.191309 | 2.834833 | 2.817858 |
| 30 | 84 | 11782 | 2.885758 | 2.571720 | 2.571720 |


Selected ages, with numerators and denominators:

| Day | Mature cohorts | Eligible IDs | O numerator / % | E numerator / % | G numerator / % |
| --- | --- | --- | --- | --- | --- |
| 0 | 114 | 15175 | 15175 / 100.000000 | 11374 / 74.952224 | 11220 / 73.937397 |
| 1 | 113 | 15079 | 2382 / 15.796804 | 1850 / 12.268718 | 1835 / 12.169242 |
| 7 | 107 | 14494 | 1072 / 7.396164 | 868 / 5.988685 | 866 / 5.974886 |
| 14 | 100 | 13791 | 711 / 5.155536 | 595 / 4.314408 | 593 / 4.299906 |
| 21 | 93 | 13048 | 462 / 3.540773 | 411 / 3.149908 | 408 / 3.126916 |
| 30 | 84 | 11782 | 340 / 2.885758 | 303 / 2.571720 | 303 / 2.571720 |


| Day | Mature cohorts | Eligible IDs | O numerator / % | E numerator / % | G numerator / % |
| --- | --- | --- | --- | --- | --- |
| 0 | 84 | 11782 | 11782 / 100.000000 | 8566 / 72.704125 | 8460 / 71.804447 |
| 1 | 84 | 11782 | 2024 / 17.178747 | 1546 / 13.121711 | 1536 / 13.036836 |
| 7 | 84 | 11782 | 955 / 8.105585 | 760 / 6.450518 | 758 / 6.433543 |
| 14 | 84 | 11782 | 630 / 5.347140 | 524 / 4.447462 | 522 / 4.430487 |
| 21 | 84 | 11782 | 418 / 3.547785 | 375 / 3.182821 | 372 / 3.157359 |
| 30 | 84 | 11782 | 340 / 2.885758 | 303 / 2.571720 | 303 / 2.571720 |


### Adjacent-day changes and local increases

The following use **common84 cohorts /11,782 IDs**. D0→D1 is shown separately because it contrasts entry-day coverage with next-day return. It is not a permanent-departure measure, and E/G were not conditioned on qualifying D0 activity.

| Definition | D0→D1 pp | Largest D1–D30 drops, pp | Local increases /29 steps | Largest rise, pp |
| --- | --- | --- | --- | --- |
| Observed | -82.821253 | D1→D2: -6.594806; D8→D9: -1.714480; D7→D8: -1.493804 | 10 | D11→D12: 1.527754 |
| Engagement | -59.582414 | D1→D2: -3.972161; D2→D3: -1.256153; D3→D4: -1.239178 | 9 | D11→D12: 0.695977 |
| Gameplay | -58.767612 | D1→D2: -3.938211; D2→D3: -1.256153; D3→D4: -1.230691 | 9 | D11→D12: 0.679002 |


There are10 positive O steps and9 E/G steps among29 transitions fromD1 toD30. Largest rise is D11→D12: O+180 IDs/+1.527754 pp; E+82/+0.695977; G+80/+0.679002. Exact-day returns can rise after missing days. No causes, interventions or weekly mechanisms were established. Selection, calendar composition and event emissions remain unresolved. All positive-step transitions (negative values for another definition are retained where appropriate):

| Transition | O change pp | E change pp | G change pp |
| --- | --- | --- | --- |
| D6→D7 | 0.441351 | 0.441351 | 0.432864 |
| D9→D10 | 1.137328 | 0.577152 | 0.560177 |
| D11→D12 | 1.527754 | 0.695977 | 0.679002 |
| D12→D13 | 0.398914 | 0.254626 | 0.271601 |
| D15→D16 | 0.415889 | 0.373451 | 0.356476 |
| D17→D18 | 0.560177 | 0.229163 | 0.229163 |
| D21→D22 | 0.101850 | 0.186726 | 0.178238 |
| D23→D24 | 0.016975 | 0.127313 | 0.127313 |
| D24→D25 | 0.042438 | -0.050925 | -0.067900 |
| D27→D28 | 0.339501 | 0.314038 | 0.322526 |


### O/E/G scope, maturity composition and cohort weighting

In common population, O−E gap is27.295875 pp atD0,4.057036 atD1 and0.314038 atD30; minimum0.237651 atD24. O−G gap is28.195553 atD0,4.141911 atD1,0.314038 atD30; minimum0.254626 atD24. E−G is at most0.899677 pp atD0; for return daysD1–D30 the maximum is0.084875 atD1. Equal E/G ages do not validate their semantics; sets are nested and counts describe qualifying recorded emissions.

Common minus horizon-specific weighted differences reach +1.381944 pp O, +0.852993 E,+0.867594 G atD1. D0 differs by0 O,−2.248099 E,−2.132950 G because common cohorts have different entry-day activity composition. D30 is identical. Therefore horizon-specific curve movement can also reflect changing eligible cohorts; age-dynamic statements above use common membership.

Weighted versus mean-cohort ranges over all31 ages:

| Scenario / definition | Min weighted−mean pp (age) | Max weighted−mean pp (age) |
| --- | --- | --- |
| horizon_specific Observed | 0.000000 (D0) | 2.345821 (D13) |
| common_d30 Observed | 0.000000 (D0) | 2.724320 (D7) |
| horizon_specific Engagement | -3.556640 (D0) | 1.645358 (D7) |
| common_d30 Engagement | -4.315657 (D0) | 1.920380 (D7) |
| horizon_specific Gameplay | -3.290194 (D0) | 1.645204 (D7) |
| common_d30 Gameplay | -4.002913 (D0) | 1.920786 (D7) |


F46's earlier positive weighted-minus-mean result applied only toD1/D7/D30 summaries. The extension toD0 shows **negative E/G weighted-minus-mean gaps** (common E−4.315657 pp, G−4.002913 pp), while O D0 is100% under either weighting. This is a different estimand/age scope, not a contradiction. It does not show that cohort size causes activity.

### Distribution of mature zero-return cells

| Definition | Mature zero cells / mature cells | Share % | Cohorts with ≥1 zero | Common84 zero cells /2604 |
| --- | --- | --- | --- | --- |
| Observed | 246 /3069 | 8.015640 | 63 | 205 |
| Engagement | 324 /3069 | 10.557185 | 72 | 275 |
| Gameplay | 326 /3069 | 10.622353 | 73 | 277 |


Zero counts by age; denominator is the number of mature cohorts for each definition, so late-age percentages must use114−N rather than114:

| Age | Mature cohorts per definition | O zero cells | E zero cells | G zero cells |
| --- | --- | --- | --- | --- |
| 0 | 114 | 0 | 0 | 0 |
| 1 | 113 | 0 | 0 | 0 |
| 2 | 112 | 0 | 0 | 0 |
| 3 | 111 | 0 | 0 | 0 |
| 4 | 110 | 0 | 1 | 1 |
| 5 | 109 | 2 | 3 | 3 |
| 6 | 108 | 1 | 2 | 2 |
| 7 | 107 | 4 | 4 | 4 |
| 8 | 106 | 4 | 6 | 6 |
| 9 | 105 | 4 | 7 | 7 |
| 10 | 104 | 10 | 13 | 14 |
| 11 | 103 | 6 | 10 | 10 |
| 12 | 102 | 7 | 9 | 10 |
| 13 | 101 | 6 | 9 | 9 |
| 14 | 100 | 7 | 10 | 10 |
| 15 | 99 | 8 | 14 | 14 |
| 16 | 98 | 6 | 11 | 11 |
| 17 | 97 | 12 | 15 | 15 |
| 18 | 96 | 14 | 16 | 16 |
| 19 | 95 | 12 | 14 | 14 |
| 20 | 94 | 8 | 13 | 13 |
| 21 | 93 | 10 | 14 | 14 |
| 22 | 92 | 11 | 13 | 13 |
| 23 | 91 | 16 | 18 | 18 |
| 24 | 90 | 13 | 17 | 17 |
| 25 | 89 | 14 | 17 | 17 |
| 26 | 88 | 14 | 19 | 19 |
| 27 | 87 | 17 | 22 | 22 |
| 28 | 86 | 10 | 10 | 10 |
| 29 | 85 | 14 | 16 | 16 |
| 30 | 84 | 16 | 21 | 21 |


AtD27 the zero-cell share is highest: O17/87=19.540230%, E/G22/87=25.287356%. All D0 cells have positive E/G coverage in this snapshot, while their proportions may be below100%. The cohort2018-08-26 has15 O and17 E/G zero cells across its31 mature ages; its whole D0–D30 window is mature. These are counts of cohort-day-definition cells, not distinct permanently departed users. A zero is no qualifying recorded event exactly on that day; unknown selection means unrecorded activity cannot be ruled out. Counts are descriptive, without automatic deletion/zero-cell exclusion.

### Early versus late cohorts on matched horizons

Split the common84 dates into two **42-date blocks**: early2018-06-12–2018-07-23, late2018-07-24–2018-09-03. Both groups are fully D30-mature and retain exactly the same group membership atD1/D7/D30. Early group has8,125 IDs, cohort sizes64–949; late3,657 IDs, sizes50–164. Equal date counts are not equal audience sizes. This is a descriptive calendar split, not matched users, random assignment or causal comparison. The first early cohort is boundary-affected by left truncation; source selection/calendar differences may also matter.

| Group/dates | Definition | N | Cohorts | Retained / eligible | Weighted % | Mean cohort % |
| --- | --- | --- | --- | --- | --- | --- |
| early 2018-06-12..2018-07-23 | Observed | 1 | 42 | 1511 / 8125 | 18.596923 | 15.861125 |
| early 2018-06-12..2018-07-23 | Engagement | 1 | 42 | 1140 / 8125 | 14.030769 | 12.811596 |
| early 2018-06-12..2018-07-23 | Gameplay | 1 | 42 | 1137 / 8125 | 13.993846 | 12.766410 |
| early 2018-06-12..2018-07-23 | Observed | 7 | 42 | 801 / 8125 | 9.858462 | 6.439086 |
| early 2018-06-12..2018-07-23 | Engagement | 7 | 42 | 626 / 8125 | 7.704615 | 5.321176 |
| early 2018-06-12..2018-07-23 | Gameplay | 7 | 42 | 625 / 8125 | 7.692308 | 5.309090 |
| early 2018-06-12..2018-07-23 | Observed | 30 | 42 | 281 / 8125 | 3.458462 | 3.008407 |
| early 2018-06-12..2018-07-23 | Engagement | 30 | 42 | 260 / 8125 | 3.200000 | 2.693550 |
| early 2018-06-12..2018-07-23 | Gameplay | 30 | 42 | 260 / 8125 | 3.200000 | 2.693550 |
| late 2018-07-24..2018-09-03 | Observed | 1 | 42 | 513 / 3657 | 14.027892 | 14.253235 |
| late 2018-07-24..2018-09-03 | Engagement | 1 | 42 | 406 / 3657 | 11.101996 | 11.390776 |
| late 2018-07-24..2018-09-03 | Gameplay | 1 | 42 | 399 / 3657 | 10.910582 | 11.198056 |
| late 2018-07-24..2018-09-03 | Observed | 7 | 42 | 154 / 3657 | 4.211102 | 4.323443 |
| late 2018-07-24..2018-09-03 | Engagement | 7 | 42 | 134 / 3657 | 3.664206 | 3.739099 |
| late 2018-07-24..2018-09-03 | Gameplay | 7 | 42 | 133 / 3657 | 3.636861 | 3.716423 |
| late 2018-07-24..2018-09-03 | Observed | 30 | 42 | 59 / 3657 | 1.613344 | 1.715881 |
| late 2018-07-24..2018-09-03 | Engagement | 30 | 42 | 43 / 3657 | 1.175827 | 1.213842 |
| late 2018-07-24..2018-09-03 | Gameplay | 30 | 42 | 43 / 3657 | 1.175827 | 1.213842 |


Weighted early-minus-late gaps O atD1/D7/D30 are4.569031/5.647360/1.845117 pp; E2.928773/4.040410/2.024173; G3.083264/4.055447/2.024173. The table retains exact numerators/denominators and equal-cohort means; the groups have unequal size distributions. No improvement/decline in true product retention or causal calendar effect is inferred.

### Cohort size and retention correlation

Across the same84 fully mature cohorts, correlate **cohort_size with cohort retention_rate**, not retained-user count (which mechanically scales with cohort size). Pearson uses ordinary cohort-level pairs; Spearman uses average ranks for ties. Every cohort gets equal weight. Pearson formula is cross-checked against Python statistics.correlation. No hypothesis tests, population p-values or causal interpretation are supplied for this selected/obfuscated sample; rates have different denominator precision and dates/size/source composition can confound associations.

| Definition | Day | Cohorts / IDs | Pearson size vs rate | Spearman size vs rate |
| --- | --- | --- | --- | --- |
| Observed | 1 | 84 /11782 | 0.360574 | 0.067509 |
| Engagement | 1 | 84 /11782 | 0.194378 | 0.036984 |
| Gameplay | 1 | 84 /11782 | 0.199856 | 0.047917 |
| Observed | 7 | 84 /11782 | 0.550880 | -0.036610 |
| Engagement | 7 | 84 /11782 | 0.451483 | -0.029156 |
| Gameplay | 7 | 84 /11782 | 0.451699 | -0.035243 |
| Observed | 30 | 84 /11782 | 0.260745 | 0.182431 |
| Engagement | 30 | 84 /11782 | 0.358059 | 0.269596 |
| Gameplay | 30 | 84 /11782 | 0.358059 | 0.269596 |


Pearson is positive, but atD7 Spearman is near zero/negative (O−0.036610, E−0.029156, G−0.035243), so a general monotone larger-cohort/better-return claim is unsupported. AtD30 rank correlations are0.182431 O and0.269596 E/G. These are aggregate associations, not effects or evidence about individual users. No Step5 anchor/activity/window sensitivity analysis is initiated.

### Validation and tolerance

**101,721 local assertions PASS;0 FAIL, including 14 synthetic assertions and50 previous-SQL/CSV fingerprint checks.** Counts include repeated per-cell tests, not independent data-validity confirmations. Types/keys/flags/counts match exactly. For rates use `math.isclose(rel_tol=1e-12, abs_tol=1e-14)` to allow insignificant binary FLOAT64 differences around division/serialization; NULL is compared as NULL, never equal to0.

| Check | Expected | Actual | Status |
| --- | --- | --- | --- |
| matrix rows | 10602 | 10602 | PASS |
| unique composite keys | 10602 | 10602 | PASS |
| cohort dates | 114 | 114 | PASS |
| 31 horizons | D0..D30 | D0..D30 | PASS |
| full grid | True | True | PASS |
| mature cells | 9207 | 9207 | PASS |
| immature cells | 1395 | 1395 | PASS |
| CSV24 overlapping rows | 1026 | 1026 | PASS |
| Observed D0 total | 15175 | 15175 | PASS |
| Engagement D0 total | 11374 | 11374 | PASS |
| Gameplay D0 total | 11220 | 11220 | PASS |
| summary rows | 186 | 186 | PASS |
| summary unique keys | 186 | 186 | PASS |
| CSV24 summary overlapping rows | 18 | 18 | PASS |


All1,026 D1/D7/D30 rows reconcile to CSV24 on exact non-rate fields and tolerance-checked rates; all18 overlapping summaries reconcile likewise. All342 D0 counts match CSV23 individually and totals15,175/11,374/11,220. Cohort_size matches CSV23 for all10,602 cells. Checks include full grid, target dates, maturity,114−N cohort counts, eligible sums from CSV23, bounds, G<=E<=O, retained maturezeros, immatureNULL, ratio-of-sums, weighted-mean identity, equal-cohort means, same common84/11,782 at all31 ages and byte-preserving summary serialization. SQL24 prefix is preserved verbatim and the executable body differs only in the two horizon expressions, supporting unchanged membership/counting logic. Unique user-day grouping and grouped return join prevent repeated-event or join inflation; raw histories are not exported/reprocessed locally.

Synthetic cases: D0 technical-only O activity with E/G0; repeated events/returns; gaps and local rise; maturezero; immatureNULL; D0 at observation end; exactD30 and day after; D31 excluded; E/G return without E/G D0; unequal cohort sizes (weighted0.5 versus mean2/3). All14 assertions pass; no monotonicity check is imposed. Additional descriptive-statistic checks:9 Pearson results vs standard-library implementation,9 early/late population reconciliations,3 age-zero distributions and overall896 zeros reconcile; formula examples validate perfect±1 correlations and tied ranks.

```json
{
  "boolean types": 11628,
  "expected/actual": 14,
  "schema": 10602,
  "key nulls": 10602,
  "sizes CSV23": 10602,
  "target maturity": 21204,
  "mature bounds": 9207,
  "mature rate": 9207,
  "rate formula": 9207,
  "D0 CSV23": 342,
  "CSV24 exact fields": 1026,
  "CSV24 rate tolerance": 1026,
  "mature zero preserved": 896,
  "immature nulls": 1395,
  "G E O nesting": 3069,
  "summary reconciliation": 186,
  "weighted ratio of sums": 186,
  "weighted mean identity": 186,
  "mean cohort formula": 186,
  "summary bounds": 186,
  "horizon mature count": 93,
  "horizon eligible IDs CSV23": 93,
  "CSV24 summary counts": 72,
  "CSV24 summary tolerance": 36,
  "common D30 population": 93,
  "summary nesting": 62,
  "shared denominator": 62,
  "SQL24 preserved prefix": 1,
  "SQL only horizon changes": 1,
  "aggregate privacy": 1,
  "synthetic technical D0": 1,
  "synthetic repeated events": 1,
  "synthetic missing days": 1,
  "synthetic local rise": 1,
  "synthetic mature zero": 1,
  "synthetic immature null": 1,
  "synthetic D0 boundary": 1,
  "synthetic D30 boundary": 1,
  "synthetic after D30 boundary": 1,
  "synthetic D31 excluded": 1,
  "synthetic E G return no E G D0": 1,
  "synthetic unequal sizes weighted": 1,
  "synthetic unequal sizes mean": 1,
  "synthetic repeated return counted once": 1,
  "previous SQL CSV immutable": 50,
  "summary roundtrip": 186
}
```

### Power BI contract — model, matrix and curve

**Long format**, one cohort×age×activity row, not a pivoted table. Composite fact key(cohort_date,day_n,activity_definition);1,026 old rows are a subset, not an additional fact to UNION without deduplication. Summary key(scenario,definition,age). Types: cohort_date/target_date DATE→Date; day_n/cohort_size INT64→Whole Number; activity_definition STRING→Text; is_mature BOOL→Boolean; retained_users nullableINT64→Whole Number; retention_rate nullableFLOAT64→Decimal/Percentage. Summary counts integers→Whole Number, scenario text, rates decimal percentages.

- **Date roles:** cohort_date selects entry cohorts; target_date selects scheduled activity dates and changes selected cohorts at a fixed age. Use separate date dimensions/roles or an explicitly activated target relationship. Do not silently use one date slicer for both roles. Historical source boundaries remain fixed.
- **Day sorting:** day_n is numeric0..30. Optional labels D0..D30 must Sort by Column day_n, not lexical order D1/D10/D2.
- **NULL versus zero:** immature retained/rate blank remains BLANK, visually distinct neutral/hatched/unavailable. Mature0 is numeric0, retained in averages and formatting. Never blanket COALESCE rates to0.
- **D0 coverage:** label D0/Day-zero Activity Coverage; O=100% by construction, E/G retain actual proportions. Do not force E/G100%, condition denominator on D0 E/G or describe D0→D1 as permanent departure.
- **Repeated denominator:** cohort_size repeats93 times per cohort (31 ages×3 definitions). SUM only within a fixed age/definition and matching mature/cohort filter. Definitions overlap; multi-age/definition totals repeat people and must be blank or separately defined. Never sum rates or average them as a substitute for ID-weighted retention.
- **Scenario filtering:** horizon_specific filters is_mature; common_d30 additionally fixes cohort_date<=2018-09-03 across every age. Scenario table may be disconnected, but measure must require a single scenario. Summary populations overlap and cannot be added.
- **Matrix visual:** rows=cohort_date, columns=numeric day_n, values=weighted recorded retention measure, single activity-definition and scenario selectors. Tooltip includes numerator, eligible denominator, target_date, maturity and definition. Column totals can aggregate disjoint cohorts at the selected age/definition; row/grand totals spanning multiple ages/definitions should be BLANK. D0 is identified as coverage.
- **Conditional formatting:** immature blanks use a separate neutral unavailable style; maturezero remains a visible0%. Use a consistent documented scale across the compared definitions/scenarios; no per-row auto-scaling. D0 can have its own clearly labelled coverage formatting so100% does not obscure D1–D30 variation; any alternate return-day scale must have explicit legend and identical bounds across comparisons. Do not use business-success thresholds without validated targets, or interpolate blank cells as0.
- **Curve visual:** X=numeric day_n, Y=weighted retention under one scenario, separate O/E/G series (each series filters a single definition); use common_d30 as primary for age dynamics with84/11,782 tooltip denominators. A horizon_specific curve must show changing counts/denominators. Show D0 as coverage, preserve local increases, no monotonic smoothing or imputation. Mean-cohort rate is a separately labelled optional series, never silently substituted. Percentages are nonadditive and Y-scale consistent across comparable panels.
- **Summary limitations:**186-row snapshot has no cohort_date key; arbitrary date/cohort filtering must recompute from matrix, not filter/average summary rows. No fact-to-fact join that replicates denominator or summary values; CSV24 must not be appended over its overlapping ages without key resolution.

Reviewed weighted-measure template (not executed PowerBI/DAX; placeholder table names):

```dax
Weighted Recorded Retention :=
VAR Scenario = SELECTEDVALUE('Maturity Scenario'[maturity_scenario])
VAR ValidContext =
    HASONEVALUE('Retention25'[activity_definition]) &&
    HASONEVALUE('Retention25'[day_n]) &&
    Scenario IN { "horizon_specific", "common_d30" }
VAR EligibleRows =
    FILTER(
        'Retention25',
        'Retention25'[is_mature] = TRUE() &&
        (Scenario = "horizon_specific" ||
         'Retention25'[cohort_date] <= DATE(2018, 9, 3))
    )
RETURN
    IF(
        ValidContext,
        DIVIDE(
            SUMX(EligibleRows, 'Retention25'[retained_users]),
            SUMX(EligibleRows, 'Retention25'[cohort_size])
        ),
        BLANK()
    )
```

The measure respects current cohort/target-date filters, applies the same eligibility to numerator/denominator, returns0 for maturezero and BLANK with no eligible row or ambiguous age/definition/scenario. Matrix multi-age totals are intentionally blank; fixed-age column totals can remain weighted. An equally weighted mean would use AVERAGEX over the same EligibleRows and be explicitly named Mean Cohort Retention. PowerBI execution, performance and visual rendering are not validated; no PBIX or PowerBI file is created.

### Execution receipt and limits

One successful mandatory Dry Run and **one real analytical SELECT**, existing runner/project/ADC/location, SELECT gate, bounded suffix, fail-closed intent log, cache disabled and1 GiB cap unchanged. Summary and all additional descriptive calculations are local.

- Estimate/actual processed **343,889,198 bytes (0.320271773 GiB)**.
- Billed volume **343,932,928 bytes**, not a monetary-charge assertion.
- Job `REDACTED_EXECUTION_ID`; completed2026-12-08 09:13:01 UTC /11:13:01 Asia/Nicosia.
- Aggregates exported through unchanged export_results to /tmp, validated, then copied to requested repository paths; no IDs/individual assignments.

```jsonl
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "25_retention_matrix.sql", "estimated_bytes": 343889198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "25_retention_matrix.sql", "estimated_bytes": 343889198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "execution_submitting"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "25_retention_matrix.sql", "estimated_bytes": 343889198, "actual_bytes_processed": 343889198, "actual_bytes_billed": 343932928, "job_id": "REDACTED_EXECUTION_ID", "status": "execution_succeeded"}
```

**Requires Validation** remains: unknown event selection/fixed50,000 rows/day, obfuscation, incomplete capture, identity stability, unknown reported timezone, left truncation and right censoring. Neither local peaks nor cohort associations are causal effects; missing recorded activity is not proof of actual inactivity/permanent departure. No installation-retention, population, predictive or causal claim is made. Early/late comparisons are descriptive and retain first-cohort boundary caveats. Phase1, prior SQL/CSV, dependencies, infrastructure, billing/cloud settings unchanged; no commit/push or PowerBI files. **Step5 Retention Sensitivity Analysis not started.**

Final verification: **22 existing mock safety-control tests PASS**. Documented local validation reproduces all101,721 assertions and a byte-identical curve summary CSV; documented descriptive analysis also reproduces. Relative file links in all four updated documents resolve, Step4 evidence fingerprints match and prior report finding blocks F01–F46 remain verbatim. git diff --check passes. These document/safety checks are separate from the101,721 per-cell/analytical assertions. Only the seven requested files were added/modified.

### Step4 evidence fingerprints

- `sql/phase2/25_retention_matrix.sql`: `dea669386ac34a3531b10d7075751ed6fc5b0b9c891507873f359f8197b7476c`
- `unavailable:25_retention_matrix.csv`: `870a4fc065b27af288292b9b89b907d8f1f714a302c56c730f240fa17ff03945`
- `data/processed/phase2/25_retention_curve_summary.csv`: `6d2375faa9d52a95c5b02fbac6570bf023a89a3409db7145e22dc13b40faaf2b`
- `sql/phase2/23_cohort_construction.sql`: `6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49`
- `data/processed/phase2/23_cohort_construction.csv`: `5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93`
- `sql/phase2/24_cohort_retention.sql`: `52f5afe4d71986dc6c4f23ce4a2b695944fd5bbaa3c44ddb284642da8764580e`
- `unavailable:24_cohort_retention.csv`: `cb55a7effb7207fb54ee5f5f872584db1a53d3a7ff223558c61382b4bd750362`
- `data/processed/phase2/24_cohort_retention_summary.csv`: `11b8015510ad485fb1ae056dc6ca35d79688a8bd2ac00d627958f892cc321ec8`

### Step4 reproducible local validation and summary

Run from repository root with existing .venv; writes only /tmp, no cloud requests.

```python
import csv,json,math,hashlib,statistics
from pathlib import Path
from datetime import date,timedelta
from collections import Counter,defaultdict
csv.field_size_limit(10_000_000);base=Path('data/processed/phase2');checks=Counter();reconciliations=[]
def ck(group,condition):
 checks[group]+=1
 assert condition,(group,checks[group])
def expected(name,e,a):
 ck('expected/actual',e==a);reconciliations.append([name,e,a,'PASS'])
def read(n):return list(csv.DictReader(next(base.glob(n+'_*')).open()))
def parse(raw):
 rows=[]
 for x in raw:
  r=dict(x)
  for k in ['cohort_date','target_date']:r[k]=date.fromisoformat(r[k])
  for k in ['day_n','cohort_size']:r[k]=int(r[k])
  ck('boolean types',r['is_mature'] in ['True','False']);r['is_mature']=r['is_mature']=='True'
  r['retained_users']=None if r['retained_users']=='' else int(r['retained_users'])
  r['retention_rate']=None if r['retention_rate']=='' else float(r['retention_rate'])
  rows.append(r)
 return rows
def close(a,b):return a is b if a is None or b is None else math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-14)
rows=parse(csv.DictReader((base/'25_retention_matrix.csv').open()))
start=date(2018,6,12);end=date(2018,10,3);defs=['Observed','Engagement','Gameplay'];horizons=list(range(31))
p23={date.fromisoformat(x['cohort_date']):x for x in read('23')};prior=parse(read('24'))
key=lambda r:(r['cohort_date'],r['day_n'],r['activity_definition'])
lookup={key(r):r for r in rows};priorlookup={key(r):r for r in prior}
expected('matrix rows',10602,len(rows));expected('unique composite keys',10602,len(lookup))
expected('cohort dates',114,len({r['cohort_date'] for r in rows}));expected('31 horizons',horizons,sorted({r['day_n'] for r in rows}))
expected('full grid',True,set(lookup)=={(d,n,a) for d in p23 for n in horizons for a in defs})
expected('mature cells',9207,sum(r['is_mature'] for r in rows));expected('immature cells',1395,sum(not r['is_mature'] for r in rows))
for r in rows:
 ck('schema',set(r)==set('cohort_date day_n target_date activity_definition cohort_size is_mature retained_users retention_rate'.split()))
 ck('key nulls',all(r[k] is not None for k in ['cohort_date','day_n','activity_definition']))
 ck('sizes CSV23',r['cohort_size']==int(p23[r['cohort_date']]['cohort_size']))
 ck('target maturity',r['target_date']==r['cohort_date']+timedelta(days=r['day_n']))
 ck('target maturity',r['is_mature']==(r['target_date']<=end)==(int(p23[r['cohort_date']]['available_followup_days'])>=r['day_n']))
 if r['is_mature']:
  ck('mature bounds',r['retained_users'] is not None and 0<=r['retained_users']<=r['cohort_size'])
  ck('mature rate',r['retention_rate'] is not None and 0<=r['retention_rate']<=1)
  ck('rate formula',close(r['retention_rate'],r['retained_users']/r['cohort_size']))
  if r['retained_users']==0:ck('mature zero preserved',r['retention_rate']==0)
 else:ck('immature nulls',r['retained_users'] is None and r['retention_rate'] is None)
 if r['day_n']==0:
  col={'Observed':'d0_observed_users','Engagement':'d0_engagement_users','Gameplay':'d0_gameplay_users'}[r['activity_definition']]
  ck('D0 CSV23',r['retained_users']==int(p23[r['cohort_date']][col]))
 if r['day_n'] in [1,7,30]:
  p=priorlookup[key(r)];ck('CSV24 exact fields',all(r[k]==p[k] for k in r if k!='retention_rate'));ck('CSV24 rate tolerance',close(r['retention_rate'],p['retention_rate']))
expected('CSV24 overlapping rows',1026,sum(r['day_n'] in [1,7,30] for r in rows))
for d in p23:
 for n in horizons:
  g={a:lookup[d,n,a] for a in defs}
  if g['Observed']['is_mature']:ck('G E O nesting',g['Gameplay']['retained_users']<=g['Engagement']['retained_users']<=g['Observed']['retained_users'])
for a,expected_d0 in zip(defs,[15175,11374,11220]):expected(a+' D0 total',expected_d0,sum(r['retained_users'] for r in rows if r['day_n']==0 and r['activity_definition']==a))
# Only validated matrix cells feed summaries. No cloud requests.
summary=[];groups=defaultdict(list)
for r in rows:groups[r['activity_definition'],r['day_n']].append(r)
for scenario in ['horizon_specific','common_d30']:
 for a in defs:
  for n in horizons:
   subset=[r for r in groups[a,n] if r['is_mature'] and (scenario=='horizon_specific' or r['cohort_date']+timedelta(days=30)<=end)]
   den=sum(r['cohort_size'] for r in subset);num=sum(r['retained_users'] for r in subset)
   summary.append({'maturity_scenario':scenario,'activity_definition':a,'day_n':n,'mature_cohort_count':len(subset),'eligible_users':den,'retained_users':num,'weighted_retention':num/den,'mean_cohort_retention':statistics.mean(r['retention_rate'] for r in subset)})
expected('summary rows',186,len(summary));expected('summary unique keys',186,len({(r['maturity_scenario'],r['activity_definition'],r['day_n']) for r in summary}))
oldsummary=list(csv.DictReader((base/'24_cohort_retention_summary.csv').open()));oldlookup={(s['maturity_scenario'],s['activity_definition'],int(s['day_n'])):s for s in oldsummary}
for s in summary:
 subset=[r for r in groups[s['activity_definition'],s['day_n']] if r['is_mature'] and (s['maturity_scenario']=='horizon_specific' or r['cohort_date']<=date(2018,9,3))]
 ck('summary reconciliation',s['retained_users']==sum(r['retained_users'] for r in subset) and s['eligible_users']==sum(r['cohort_size'] for r in subset))
 ck('weighted ratio of sums',s['weighted_retention']==s['retained_users']/s['eligible_users'])
 ck('weighted mean identity',close(s['weighted_retention'],sum(r['retention_rate']*r['cohort_size'] for r in subset)/s['eligible_users']))
 ck('mean cohort formula',close(s['mean_cohort_retention'],sum(r['retention_rate'] for r in subset)/len(subset)))
 ck('summary bounds',0<=s['mean_cohort_retention']<=1 and 0<=s['weighted_retention']<=1)
 n=s['day_n']
 if s['maturity_scenario']=='horizon_specific':
  ck('horizon mature count',s['mature_cohort_count']==114-n)
  ck('horizon eligible IDs CSV23',s['eligible_users']==sum(int(v['cohort_size']) for d,v in p23.items() if d+timedelta(days=n)<=end))
 else:
  ck('common D30 population',s['mature_cohort_count']==84 and s['eligible_users']==11782 and {r['cohort_date'] for r in subset}=={d for d in p23 if d<=date(2018,9,3)})
 if n in [1,7,30]:
  old=oldlookup[s['maturity_scenario'],s['activity_definition'],n]
  for k in ['day_n','mature_cohort_count','eligible_users','retained_users']:ck('CSV24 summary counts',s[k]==int(old[k]))
  for k in ['weighted_retention','mean_cohort_retention']:ck('CSV24 summary tolerance',close(s[k],float(old[k])))
expected('CSV24 summary overlapping rows',18,sum(s['day_n'] in [1,7,30] for s in summary))
for n in horizons:
 for scenario in ['horizon_specific','common_d30']:
  g={s['activity_definition']:s for s in summary if s['maturity_scenario']==scenario and s['day_n']==n}
  ck('summary nesting',g['Gameplay']['retained_users']<=g['Engagement']['retained_users']<=g['Observed']['retained_users'])
  ck('shared denominator',len({s['eligible_users'] for s in g.values()})==1)
s24=Path('sql/phase2/24_cohort_retention.sql').read_text();s25=Path('sql/phase2/25_retention_matrix.sql').read_text()
prefix=s24[s24.index('WITH events AS'):s24.index('), exact_returns AS')];ck('SQL24 preserved prefix',prefix in s25)
ck('SQL only horizon changes',s24[s24.index('WITH events AS'):].replace('IN (1, 7, 30)','BETWEEN 0 AND 30').replace('UNNEST([1, 7, 30])','UNNEST(GENERATE_ARRAY(0, 30))')==s25[s25.index('WITH events AS'):])
ck('aggregate privacy','user_pseudo_id' not in rows[0] and 'user_pseudo_id' not in summary[0])
# Independent set model for D0..D30 exact activity with common O membership.
def model(events):
 byid=defaultdict(set)
 for uid,day,activity in events:byid[uid].add((day,activity))
 anchors={u:min(d for d,a in ev) for u,ev in byid.items()}
 out={}
 for day in set(anchors.values()):
  members={u for u,d in anchors.items() if d==day}
  for n in horizons:
   target=day+timedelta(days=n)
   for activity in defs:
    count=None if target>end else sum(any(d==target and (activity=='Observed' or a==activity or (activity=='Engagement' and a=='Gameplay')) for d,a in byid[u]) for u in members)
    out[day,n,activity]=(len(members),count,None if count is None else count/len(members))
 return out
D=start;cases=[('u',D,'Observed'),('u',D+timedelta(days=7),'Gameplay'),('v',D,'Observed'),('v',D+timedelta(days=6),'Gameplay'),('v',D+timedelta(days=8),'Gameplay')];m=model(cases)
ck('synthetic technical D0',m[D,0,'Observed']==(2,2,1) and m[D,0,'Engagement']==m[D,0,'Gameplay']==(2,0,0))
ck('synthetic repeated events',m==model(cases+cases))
ck('synthetic missing days',m[D,1,'Observed']==(2,0,0) and m[D,7,'Observed'][1]==1)
ck('synthetic local rise',m[D,5,'Observed'][2]<m[D,6,'Observed'][2])
ck('synthetic mature zero',m[D,30,'Observed']==(2,0,0))
last=model([('last',end,'Observed')]);ck('synthetic immature null',last[end,1,'Observed']==(1,None,None))
ck('synthetic D0 boundary',last[end,0,'Observed']==(1,1,1))
cutoff=end-timedelta(days=30);bound=model([('b',cutoff,'Observed'),('b',end,'Gameplay')]);ck('synthetic D30 boundary',bound[cutoff,30,'Gameplay']==(1,1,1))
late=cutoff+timedelta(days=1);ck('synthetic after D30 boundary',model([('b',late,'Observed')])[late,30,'Observed']==(1,None,None))
ck('synthetic D31 excluded',model([('u',D,'Observed')])==model([('u',D,'Observed'),('u',D+timedelta(days=31),'Gameplay')]))
ck('synthetic E G return no E G D0',m[D,7,'Engagement'][1]==m[D,7,'Gameplay'][1]==1)
u=[('a',D,'Observed'),('a',D+timedelta(days=1),'Observed')];D2=D+timedelta(days=2);u += [(str(i),D2,'Observed') for i in range(3)]+[('0',D2+timedelta(days=1),'Observed')];mm=model(u);vv=[mm[d,1,'Observed'] for d in [D,D2]]
ck('synthetic unequal sizes weighted',sum(x[1] for x in vv)/sum(x[0] for x in vv)==.5)
ck('synthetic unequal sizes mean',math.isclose(statistics.mean(x[2] for x in vv),2/3))
ck('synthetic repeated return counted once',model([('u',D,'Observed')]+[('u',D+timedelta(days=1),'Gameplay')]*5)[D,1,'Gameplay'][1]==1)
for path,digest in {'sql/phase2/07_event_parameter_inventory_sample.sql': '3864d073dff997a2e6232212019d0fa2c101b002e90b20d91d1c4b8324a3aa10', 'sql/phase2/14_numeric_parameter_quality.sql': '46e6c1bfd253f1fe107c752a5a4f27d19e325675550887f068f5ca24122da78e', 'sql/phase2/22_cohort_anchor_validation.sql': '4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f', 'sql/phase2/15_daily_product_metrics.sql': '9276975aca5ae4132fc07c0fa0f9c284bdc0d45644fdfec44fba37728b4d28ee', 'sql/phase2/11_duplicate_candidates.sql': '2715c528149ea078ea5890f7bd1d18d1ab1b78b13c0d9eb097a8eaff2efa88b9', 'sql/phase2/04_dataset_overview.sql': '2ab2b324bc19eeb4d3cf55b2b3e64cead49f812ce87484be274bad655645b8c1', 'sql/phase2/02_observation_period.sql': '7c9e5a1a7f6490daa7ba574adc7741b95a56d6c1ce0ccd4a7ce1898456161b54', 'sql/phase2/24_cohort_retention.sql': '52f5afe4d71986dc6c4f23ce4a2b695944fd5bbaa3c44ddb284642da8764580e', 'sql/phase2/10_timestamp_quality.sql': '397674eacdaef05f14ddd44c0aea8c4944cb3d6784ac6e982b271a1db5605084', 'sql/phase2/19_session_timeout_sensitivity.sql': 'aa4d13a137e5cbf2c67b917b85463b1866907271cf60e3cfdfa5222c82bd8ecc', 'sql/phase2/06_nested_schema.sql': 'e0ceb33271d8e1bad02be5cf4833d0ddd3b17096281d7d53eb0bcaca2ddf163a', 'sql/phase2/17_event_gap_analysis.sql': '6b2e89088ce913450d3500a3ae129d0b58a1a70dedfdc64762e349b93e1541d5', 'sql/phase2/23_cohort_construction.sql': '6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49', 'sql/phase2/03_dataset_schema.sql': '6a1a9d8e977d351d09548a8a5e6de5b00f298bba403f40262f44a505b1181e12', 'sql/phase2/09_daily_data_quality.sql': 'fcc2e74579cbd07b488dc021494a1107dc82184d46283ca69f3229991f7a5206', 'sql/phase2/21_daily_engagement_time.sql': '11aad08552316ccfb4b609bf11ae7eff060ddf06299153cc8bd24eb36d66691d', 'sql/phase2/20_daily_session_metrics.sql': 'dd2f107f61ff29aeae0a82a00fdb6ba0fece9a23829a3d6618799e0318501d38', 'sql/phase2/18_session_reconstruction.sql': '0eeee3c6e423f12fefb06d7fa1f1d28d6b60164ed8c2e88ec9cfc5859e33a0d4', 'sql/phase2/13_event_parameter_coverage.sql': '47cb4c99507d42cd1cdb93bfe602cae05081ad858200e7f9ec8375263ac3c6b4', 'sql/phase2/05_event_inventory.sql': '31beaf56e1afa99ec1cc01dfdb52ef252cf8a729e9b46af2e0a5d4d73de3487e', 'sql/phase2/12_cohort_eligibility.sql': 'd6324560b2966f5dedb01a5ed85c75b151cead462295699449bd00204fc014ac', 'sql/phase2/01_table_inventory.sql': 'cc77fcc2f140bd08322ba4c42c6db479123943eb6eb8ed4863c290ec7d1aa3f9', 'sql/phase2/16_activity_definition_comparison.sql': 'ea31054592f89a108b61cdd233d8aeabcf830fff233ebb09d2604ae9ad312325', 'sql/phase2/08_schema_consistency.sql': 'ea483f3252d14a0874b19292311a6adb2f22b58da841f8b94087707a93b991f5', 'sql/phase2/count_events_20180612.sql': '1cd5cadf4a6f7323190cafbc11107084f41894aa7bba0407ddb1afae6b12562e', 'data/processed/phase2/02_observation_period.csv': 'e0d8409c2be337ef980204de65878cc74bf7c493d783c4d4798fba0bd46b00ae', 'data/processed/phase2/04_dataset_overview.csv': '4fbe933ea515a8561bf09d8fffda7e39fafbbe754514bc65aa6ba2642ec73b36', 'data/processed/phase2/11_duplicate_candidates.csv': 'c8882c6ed9f8a65572354eed2d8977616cb46c962338d701958e404a42ca3278', 'data/processed/phase2/06_nested_schema.csv': '155d4ffc63bdfe04801b814ea1ba24a41b923defae8d578a4bd73f3c18e86a83', 'data/processed/phase2/19_session_timeout_sensitivity.csv': '020eec39cf4ede4bb3ef8f40bfc7179dd790c58df99cde31fe929d2da3daa769', 'data/processed/phase2/10_timestamp_quality.csv': '28ad02766066b18f8512072aef63e8fc6e8613c31dcd19259c0e728a29ec9b1a', 'unavailable:24_cohort_retention.csv': 'cb55a7effb7207fb54ee5f5f872584db1a53d3a7ff223558c61382b4bd750362', 'data/processed/phase2/22_cohort_anchor_validation.csv': 'd326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541', 'data/processed/phase2/15_daily_product_metrics.csv': '23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc', 'unavailable:07_event_parameter_inventory_sample.csv': '0abdce35bc4bcee9b33627000b547cf4ce1807af3ecb8ee07ba854d2d9af6cf1', 'unavailable:14_numeric_parameter_quality.csv': '305ee8736daebd7e052fd2cabc9be34161da4d9b6eed5081906915e858b0d95a', 'unavailable:12_cohort_eligibility.csv': 'da87e94b2736d5910d7705ad5d3503180df73bebfbee67be4c0b651ebc27d6e9', 'unavailable:05_event_inventory.csv': '35009b6b174d49391824658233d4419195906d0217ad9d2a08f1de54bd102900', 'unavailable:13_event_parameter_coverage.csv': '6cf8242eb896bbc7e47f933e43df99fd95aca43010b50860a42cd9e5d632f105', 'data/processed/phase2/08_schema_consistency.csv': '6018341a0b540b4b442047ab358bb5a2c9eba472c1c02934ccbdf455251df012', 'data/processed/phase2/16_activity_definition_comparison.csv': 'd511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d', 'data/processed/phase2/01_table_inventory.csv': 'dfa23268a7863f007a48b0f48404b9ea6817ebd8d3c5677186bca55060c7a065', 'data/processed/phase2/17_event_gap_analysis.csv': 'fa232724e950e50dd0fbb589c4ebb97d32306579facd53bf3e8e9910fe025384', 'data/processed/phase2/18_session_reconstruction.csv': '23e39aacc151577b2c35ee994914597839d9a4684af8b46deb5e2d227a5fb18c', 'data/processed/phase2/24_cohort_retention_summary.csv': '11b8015510ad485fb1ae056dc6ca35d79688a8bd2ac00d627958f892cc321ec8', 'unavailable:20_daily_session_metrics.csv': 'e468acd6011a1c7d26d6293fcfa3cce426340c56f35307585db8a17dc63d894e', 'unavailable:21_daily_engagement_time.csv': '3dda2294c93fd9c9da2a9018ea54f5133d4eaaed7521bc433dee4392fc2f9675', 'data/processed/phase2/23_cohort_construction.csv': '5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93', 'data/processed/phase2/09_daily_data_quality.csv': 'f359f4d4daa9a17e7f2f28e3ebf60e544e42fc451a2d695f343af6f4a36492ad', 'data/processed/phase2/03_dataset_schema.csv': '88249ec5f5c78a7819cb226bb017dfc103d1f6049c85061503c68cbd675113e3'}.items():ck('previous SQL CSV immutable',hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest)
with open('PUBLIC_LOCAL_ARTIFACTS/25_retention_curve_summary.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
for raw,s in zip(csv.DictReader(open('PUBLIC_LOCAL_ARTIFACTS/25_retention_curve_summary.csv')),summary):ck('summary roundtrip',all(raw[k]==str(value) for k,value in s.items()))
result={'assertions':sum(checks.values()),'synthetic_assertions':sum(v for k,v in checks.items() if k.startswith('synthetic')),'groups':dict(checks),'fail':0,'expected_actual':reconciliations,'mature_zero_cells':sum(r['is_mature'] and r['retained_users']==0 for r in rows),'immature_cells':sum(not r['is_mature'] for r in rows)}
Path('PUBLIC_LOCAL_ARTIFACTS/step4_validation.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
```

### Step4 reproducible descriptive calculations

Local calculations only, no individual export or warehouse query.

```python
import csv,json,math,statistics
from datetime import date
from collections import Counter,defaultdict
from pathlib import Path
matrix=list(csv.DictReader(open('unavailable:25_retention_matrix.csv')))
for r in matrix:
 for k in ['cohort_date','target_date']:r[k]=date.fromisoformat(r[k])
 for k in ['day_n','cohort_size']:r[k]=int(r[k])
 r['is_mature']=r['is_mature']=='True';r['retained_users']=None if r['retained_users']=='' else int(r['retained_users']);r['retention_rate']=None if r['retention_rate']=='' else float(r['retention_rate'])
summary=list(csv.DictReader(open('data/processed/phase2/25_retention_curve_summary.csv')))
for r in summary:
 for k in ['day_n','mature_cohort_count','eligible_users','retained_users']:r[k]=int(r[k])
 for k in ['weighted_retention','mean_cohort_retention']:r[k]=float(r[k])
lookup={(s['maturity_scenario'],s['activity_definition'],s['day_n']):s for s in summary};defs=['Observed','Engagement','Gameplay'];common=[r for r in matrix if r['cohort_date']<=date(2018,9,3)]
analysis={'curves':{},'gaps':{},'population_effect':{},'weighting':{},'zero_distribution':{},'cohort_groups':[],'correlations':[]}
for a in defs:
 curve=[lookup['common_d30',a,n] for n in range(31)]
 deltas=[{'from':n-1,'to':n,'pp':100*(curve[n]['weighted_retention']-curve[n-1]['weighted_retention']),'numerator_change':curve[n]['retained_users']-curve[n-1]['retained_users']} for n in range(1,31)]
 analysis['curves'][a]={'d0_d1':deltas[0],'largest_drops_excluding_d0':sorted([d for d in deltas[1:] if d['pp']<0],key=lambda d:d['pp'])[:3],'positive_steps':[d for d in deltas if d['pp']>0],'largest_rise':max(deltas[1:],key=lambda d:d['pp'])}
 effects=[{'day_n':n,'pp':100*(lookup['common_d30',a,n]['weighted_retention']-lookup['horizon_specific',a,n]['weighted_retention'])} for n in range(31)]
 analysis['population_effect'][a]={'min':min(effects,key=lambda d:d['pp']),'max':max(effects,key=lambda d:d['pp'])}
 for scenario in ['horizon_specific','common_d30']:
  ds=[{'day_n':n,'pp':100*(lookup[scenario,a,n]['weighted_retention']-lookup[scenario,a,n]['mean_cohort_retention'])} for n in range(31)]
  analysis['weighting'][scenario+' '+a]={'min':min(ds,key=lambda d:d['pp']),'max':max(ds,key=lambda d:d['pp'])}
 zeros=[r for r in matrix if r['activity_definition']==a and r['is_mature'] and r['retained_users']==0]
 byage=[{'day_n':n,'zero_cells':sum(r['day_n']==n for r in zeros),'mature_cells':114-n,'zero_pct':100*sum(r['day_n']==n for r in zeros)/(114-n)} for n in range(31)]
 bycohort=Counter(r['cohort_date'].isoformat() for r in zeros)
 analysis['zero_distribution'][a]={'zeros':len(zeros),'mature_cells':3069,'by_age':byage,'cohorts_with_any_zero':len(bycohort),'top_cohorts':bycohort.most_common(5),'common_zeros':sum(r['activity_definition']==a and r['is_mature'] and r['retained_users']==0 for r in common)}
for a,b in [('Observed','Engagement'),('Observed','Gameplay'),('Engagement','Gameplay')]:
 g=[{'day_n':n,'pp':100*(lookup['common_d30',a,n]['weighted_retention']-lookup['common_d30',b,n]['weighted_retention'])} for n in range(31)]
 analysis['gaps'][a+'-'+b]={'max':max(g,key=lambda d:d['pp']),'min':min(g,key=lambda d:d['pp']),'max_excluding_d0':max(g[1:],key=lambda d:d['pp'])}
# Equal-sized calendar blocks on the same D30-mature observation population.
for label,lo,hi in [('early',date(2018,6,12),date(2018,7,23)),('late',date(2018,7,24),date(2018,9,3))]:
 for n in [1,7,30]:
  for a in defs:
   rs=[r for r in common if lo<=r['cohort_date']<=hi and r['day_n']==n and r['activity_definition']==a]
   assert len(rs)==42 and all(r['is_mature'] for r in rs)
   den=sum(r['cohort_size'] for r in rs);num=sum(r['retained_users'] for r in rs)
   analysis['cohort_groups'].append({'group':label,'start':lo.isoformat(),'end':hi.isoformat(),'cohort_count':len(rs),'activity_definition':a,'day_n':n,'eligible_users':den,'retained_users':num,'weighted_retention':num/den,'mean_cohort_retention':statistics.mean(r['retention_rate'] for r in rs),'min_cohort_size':min(r['cohort_size'] for r in rs),'max_cohort_size':max(r['cohort_size'] for r in rs)})
def pearson(x,y):
 mx=statistics.mean(x);my=statistics.mean(y)
 return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
def ranks(x):
 vals=sorted(set(x));rank={v:1+sum(a<v for a in x)+(sum(a==v for a in x)-1)/2 for v in vals}
 return [rank[v] for v in x]
# Independent formula checks of the local descriptive statistics.
assert math.isclose(pearson([1,2,3],[2,4,6]),1,abs_tol=1e-14)
assert math.isclose(pearson([1,2,3],[6,4,2]),-1,abs_tol=1e-14)
assert ranks([4,1,1,2])==[4,1.5,1.5,3]
for n in [1,7,30]:
 for a in defs:
  rs=[r for r in common if r['day_n']==n and r['activity_definition']==a]
  x=[r['cohort_size'] for r in rs];y=[r['retention_rate'] for r in rs]
  analysis['correlations'].append({'activity_definition':a,'day_n':n,'cohort_count':84,'eligible_users':11782,'pearson_size_vs_rate':pearson(x,y),'spearman_size_vs_rate':pearson(ranks(x),ranks(y))})
Path('PUBLIC_LOCAL_ARTIFACTS/step4_analysis.json').write_text(json.dumps(analysis,indent=2))
for key in ['curves','gaps','population_effect','weighting','cohort_groups','correlations']:print(key,json.dumps(analysis[key],indent=2))
print('ZERO SUMMARY',json.dumps({a:{k:v for k,v in x.items() if k!='by_age'} for a,x in analysis['zero_distribution'].items()},indent=2))
print('SELECTED METRICS')
for n in [0,1,7,14,21,30]:
 print(n,[(scenario,a,lookup[scenario,a,n]['retained_users'],lookup[scenario,a,n]['eligible_users'],100*lookup[scenario,a,n]['weighted_retention']) for scenario in ['horizon_specific','common_d30'] for a in defs])
```


## Step 5 — Retention sensitivity: cohort anchors (2026-12-08)

**Completed; Phase2.6 In Progress. Step6 Validation & Documentation has not started. Requires Validation retained.** [SQL26](../sql/phase2/26_retention_sensitivity.sql), [aggregate sensitivity CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparison CSV26](../data/processed/phase2/26_retention_sensitivity_comparison.csv). Preparation reviewed SQL/CSV22–25, this methodology, metric definitions and cumulative report. No Phase1 reread; historical SQL/CSV/findings unchanged.

### Anchors, histories and calendar policy

A reproduces SQL22: earliest valid positive/safely converted first_open timestamp, minimum valid reported date at that timestamp for deterministic ties; if no valid tied date, A missing (no later-open fallback). A UTC uses that first timestamp's UTC date with the same reported-anchor availability. B uses earliest valid positive/safely converted user_first_touch_timestamp as UTC date; multiple values flagged through minimum/maximum consistency, no silent correction. C reported is minimum valid reported event_date across all event types; C UTC is minimum valid event UTC date, an explicit calendar-specific first-observation rule, not conversion of an unknown reported timezone. None is a confirmed installation date.

Anchors use **all available source history** in reported tables2018-06-12–2018-10-03, before window/eligibility filters. No re-anchoring to the first interior UTC day. Exact non-NULL/nonblank IDs are not trimmed/merged. Reported date validity and positive safe timestamp rules match SQL22; reported retention has no global timestamp eligibility requirement. Same unchanged SQL23 O/E/G allowlists, no E/G D0 condition. Joint reported/UTC date cells compress repeated events, then a separate ID×basis×date user-day uses LOGICAL_OR E/G flags. One per-ID history and EXISTS at anchor+N count each member once, irrespective of repeated events. UTC activity requires a valid event timestamp; all relevant source dates/timestamps are valid in this snapshot.

**Reported primary window:**2018-06-12–2018-10-03 inclusive. Retention implementation is limited to A/C because B has no validated reported-timezone conversion. Reported C native is the exact SQL24 baseline. Reported A/C are compared only within this calendar, not against B UTC values.

**Primary UTC conservative window:**2018-06-13–2018-10-02 inclusive. Require anchor within the window and anchor+N<=October2 for N1/7/30. Last mature anchors areOctober1/September25/September2. Anchors remain based on full source history. This intentionally excludes UTCJune12 andOctober3/4 as edge-adjacent dates, including an extra end-date margin; it is a conservative analytical convention, not a theorem that October3 is incomplete or interior capture is complete.

Observed event UTC bounds are2018-06-12–2018-10-04. UTCJune12 has34,489 events, first at07:00:10.908005; UTCOctober4 has11,743 events, last at07:01:23.482. The source covers115 observed UTC dates. UTC minus reported date is0 on3,764,482 events and+1 on1,935,518. End dates are potentially partial/edge-exposed; event presence/min-max time or daily table existence is **not proof of full-day coverage**. Unknown sample selection applies even to interior days. October3 is also excluded from the primary UTC window to avoid silently assuming endpoint-adjacent completeness.

**UTC_boundary_diagnostic:** native anchors with June12–October3 anchor/target window, still using consistent UTC activity. This is a clearly separate edge-inclusive diagnostic with no full-day assurance, not a second primary calendar or a mixed reported/UTC return. It explains differences from SQL22's provisional B calendar-maturity counts. B UTC under the old reported-label window has6,078 within dates; strict UTC has5,949 (54 more IDs before the strict start,75 more after the strict end relative to the old classification). Native B D1/D7/D30 strict counts5,888/5,608/4,312 versus SQL22's6,003/5,715/4,426. Dates before/after windows remain in diagnostics, not corrected/deleted.

### Predeclared scenarios, keys and expected row count

Output composite key **(calendar_basis,population_scenario,comparison_group,anchor_definition,activity_definition,day_n)**. Basis/scenario/group/anchor combinations below are a closed set defined before the sole SELECT; every slot crosses3 definitions×3 horizons, including an empty population if one occurs.

| Basis | Scenario | Groups / anchors | Rows |
|---|---|---|---:|
| reported | native | native:A,C |18|
| reported | pairwise_common | A-C:A,C |18|
| reported | matched_dates | A-C:A,C |18|
| UTC | native | native:A,B,C |27|
| UTC | pairwise_common | A-C,A-B,B-C:each pair's two anchors |54|
| UTC | matched_dates | A-C,A-B,B-C:each pair's two anchors |54|
| UTC | three_way_common | A-B-C:A,B,C |27|
| reported and UTC | calendar_common | A_calendar:A; C_calendar:C on IDs mature on both bases |36|
| UTC | no_touch_inversion | B_quality:B; exclude any per-ID absolute inversion |9|
| UTC_boundary_diagnostic | native | native:A,B,C |27|
| Total |32 slots ×9 | |**288**|

Native uses each anchor's own nonmissing in-window mature population. Pairwise common requires both anchors mature in that basis atN; three-way requires all three, and is never substituted for pairwise. Matched dates additionally require equality of the pair's dates, so exact-day counts/rates must agree. Distinct mature_cohort_count is anchor-specific in a common-ID population and need not equal across anchors; **eligible_users** must equal. calendar_common holds IDs fixed between reported/UTC for the same named anchor, comparing the whole calendar rule (anchor date plus activity date), not a pure timezone causal effect.

First-touch anomaly rule: all native/common/matched populations retain in-window valid first-touch anomalies. `eligible_touch_inversion_ids` counts eligible IDs with any touch_ts>event_ts across source history, for any anchor. Only the explicitly labelled B_quality scenario excludes these IDs. Formally valid dates such as1970-02-08 remain in anchor diagnostics/source histories but are ineligible for incident in-window retention. No arbitrary plausible-install threshold or repair is applied. Missing anchors, invalid dates/timestamps and before/after-window/immature anchors are excluded only by declared eligibility; no qualifying return is zero, not missing activity.

CSV26 has **288 rows ×12 columns**: the10 requested fields plus eligible_touch_inversion_ids and diagnostics_json. The single nonblank diagnostics_json cell contains only source/anchor/day aggregates, including115 UTC-day counts/extrema; other rows have blank diagnostic payloads. Types: key strings/text; day_n/counts INT64/Whole Number; weighted_retention nullableFLOAT64/Percentage; diagnostic JSON text. Zero denominator gives eligible/retained/cohort count0 and rateNULL, never rate0. All288 observed populations are nonempty; empty handling is tested synthetically.

Local comparison CSV has **117 rows ×35 columns**. Key(comparison_type,calendar_basis,comparison_group,activity_definition,day_n). It contains36 pairwise,27 three_way,18 calendar_control,9 touch_inversion_exclusion and27 boundary_window comparisons. Pairwise rows include matched-date fields; three-way rows leave themNULL to avoid conflating populations. Relative difference=(left−reference)/reference, only for nonzero reference. Signed pp and absolute-magnitude pp are both retained, along with raw numerators/denominators and excluded counts. Every comparison is local, with no warehouse query.

### Native A/B/C results

Each return cell shows numerator / percentage; eligible denominator is in its own column. No reported B rate is invented.

| Basis | Anchor | N | Mature cohort dates | Eligible IDs | O retained / rate | E retained / rate | G retained / rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| reported | A | 1 | 108 | 4251 | 915 / 21.524347% | 756 / 17.784051% | 746 / 17.548812% |
| reported | A | 7 | 102 | 3998 | 223 / 5.577789% | 194 / 4.852426% | 192 / 4.802401% |
| reported | A | 30 | 79 | 2963 | 62 / 2.092474% | 45 / 1.518731% | 45 / 1.518731% |
| reported | C | 1 | 113 | 15079 | 2382 / 15.796804% | 1850 / 12.268718% | 1835 / 12.169242% |
| reported | C | 7 | 107 | 14494 | 1072 / 7.396164% | 868 / 5.988685% | 866 / 5.974886% |
| reported | C | 30 | 84 | 11782 | 340 / 2.885758% | 303 / 2.571720% | 303 / 2.571720% |
| UTC | A | 1 | 110 | 4159 | 973 / 23.395047% | 804 / 19.331570% | 799 / 19.211349% |
| UTC | A | 7 | 104 | 3921 | 233 / 5.942362% | 201 / 5.126243% | 199 / 5.075236% |
| UTC | A | 30 | 81 | 2890 | 61 / 2.110727% | 49 / 1.695502% | 49 / 1.695502% |
| UTC | B | 1 | 111 | 5888 | 1265 / 21.484375% | 1034 / 17.561141% | 1028 / 17.459239% |
| UTC | B | 7 | 105 | 5608 | 368 / 6.562054% | 303 / 5.402996% | 299 / 5.331669% |
| UTC | B | 30 | 82 | 4312 | 95 / 2.203154% | 78 / 1.808905% | 78 / 1.808905% |
| UTC | C | 1 | 111 | 14615 | 2418 / 16.544646% | 1891 / 12.938762% | 1881 / 12.870339% |
| UTC | C | 7 | 105 | 14040 | 938 / 6.680912% | 751 / 5.349003% | 749 / 5.334758% |
| UTC | C | 30 | 82 | 11324 | 338 / 2.984811% | 306 / 2.702225% | 305 / 2.693395% |


### Pairwise common and exclusions

Left/right follow the pair name. O gaps are signed left−right; complete O/E/G rates, relative/absolute differences and decompositions are in comparison CSV. Common O/E/G numerators and matched denominator are inspectable below.

| Basis / pair | N | Common IDs | O retained L/R | E retained L/R | G retained L/R | O native gap pp | O common gap pp | Excluded native L/R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reported A-C | 1 | 4251 | 915 / 913 | 756 / 754 | 746 / 744 | 5.727544 | 0.047048 | 0 / 10828 |
| reported A-C | 7 | 3998 | 223 / 224 | 194 / 195 | 192 / 193 | -1.818375 | -0.025013 | 0 / 10496 |
| reported A-C | 30 | 2963 | 62 / 64 | 45 / 47 | 45 / 47 | -0.793284 | -0.067499 | 0 / 8819 |
| UTC A-C | 1 | 4159 | 973 / 971 | 804 / 802 | 799 / 797 | 6.850401 | 0.048088 | 0 / 10456 |
| UTC A-C | 7 | 3921 | 233 / 234 | 201 / 201 | 199 / 199 | -0.738550 | -0.025504 | 0 / 10119 |
| UTC A-C | 30 | 2890 | 61 / 64 | 49 / 52 | 49 / 52 | -0.874084 | -0.103806 | 0 / 8434 |
| UTC A-B | 1 | 4147 | 968 / 967 | 799 / 798 | 794 / 793 | 1.910672 | 0.024114 | 12 / 1741 |
| UTC A-B | 7 | 3909 | 229 / 229 | 197 / 197 | 195 / 195 | -0.619693 | 0.000000 | 12 / 1699 |
| UTC A-B | 30 | 2882 | 61 / 61 | 49 / 49 | 49 / 49 | -0.092427 | 0.000000 | 8 / 1430 |
| UTC B-C | 1 | 5873 | 1265 / 1323 | 1034 / 1075 | 1028 / 1068 | 4.939729 | -0.987570 | 15 / 8742 |
| UTC B-C | 7 | 5521 | 361 / 321 | 299 / 272 | 295 / 270 | -0.118857 | 0.724506 | 87 / 8519 |
| UTC B-C | 30 | 3929 | 78 / 73 | 64 / 61 | 64 / 61 | -0.781657 | 0.127259 | 383 / 7395 |


For reported A/C D1 native O gap+5.727544 pp shrinks to+0.047048 on4,251 common IDs. D7 changes−1.818375 to−0.025013; D30−0.793284 to−0.067499. This demonstrates population-composition sensitivity; it does not identify a causal anchor effect. UTC B/C D1 changes+4.939729 native to−0.987570 common, and D7−0.118857 to+0.724506. Native comparisons alone can change sign relative to common populations.

### Three-way common, kept separate

| UTC anchor | N | Common IDs | O retained / rate | E retained / rate | G retained / rate |
| --- | --- | --- | --- | --- | --- |
| A | 1 | 4147 | 968 / 23.342175% | 799 / 19.266940% | 794 / 19.146371% |
| B | 1 | 4147 | 967 / 23.318061% | 798 / 19.242826% | 793 / 19.122257% |
| C | 1 | 4147 | 969 / 23.366289% | 800 / 19.291054% | 795 / 19.170485% |
| A | 7 | 3909 | 229 / 5.858276% | 197 / 5.039652% | 195 / 4.988488% |
| B | 7 | 3909 | 229 / 5.858276% | 197 / 5.039652% | 195 / 4.988488% |
| C | 7 | 3909 | 229 / 5.858276% | 197 / 5.039652% | 195 / 4.988488% |
| A | 30 | 2882 | 61 / 2.116586% | 49 / 1.700208% | 49 / 1.700208% |
| B | 30 | 2882 | 61 / 2.116586% | 49 / 1.700208% | 49 / 1.700208% |
| C | 30 | 2882 | 61 / 2.116586% | 49 / 1.700208% | 49 / 1.700208% |


The three-way IDs are4,147/3,909/2,882 for D1/D7/D30. OnD7 andD30 all three anchors have identical O/E/G retained counts and rates; onD1 O counts968/967/969 differ by at most2 IDs. This is restricted common membership, not agreement on all IDs or validation of first-touch semantics. Each horizon has its own intersection; these populations are not held fixed across horizons.

### Matched-date invariants

| Basis / pair | N | Matched IDs | O retained (each anchor) | E retained (each) | G retained (each) | Rate gaps pp |
| --- | --- | --- | --- | --- | --- | --- |
| reported A-C | 1 | 4239 | 910 | 751 | 741 | 0 /0 /0 |
| reported A-C | 7 | 3986 | 221 | 192 | 190 | 0 /0 /0 |
| reported A-C | 30 | 2955 | 62 | 45 | 45 | 0 /0 /0 |
| UTC A-C | 1 | 4146 | 968 | 799 | 794 | 0 /0 /0 |
| UTC A-C | 7 | 3908 | 229 | 197 | 195 | 0 /0 /0 |
| UTC A-C | 30 | 2881 | 61 | 49 | 49 | 0 /0 /0 |
| UTC A-B | 1 | 4146 | 967 | 798 | 793 | 0 /0 /0 |
| UTC A-B | 7 | 3908 | 229 | 197 | 195 | 0 /0 /0 |
| UTC A-B | 30 | 2882 | 61 | 49 | 49 | 0 /0 /0 |
| UTC B-C | 1 | 4819 | 1130 | 926 | 921 | 0 /0 /0 |
| UTC B-C | 7 | 4560 | 269 | 229 | 227 | 0 /0 /0 |
| UTC B-C | 30 | 3500 | 66 | 54 | 54 | 0 /0 /0 |


All72 matched output rows have identical pairwise counts/rates. Reported A/C matched IDs4,239/3,986/2,955; UTC A/C4,146/3,908/2,881; UTC A/B4,146/3,908/2,882; UTC B/C4,819/4,560/3,500. Equality is expected because same IDs, dates and return definitions imply the same target-day set. It is an implementation invariant, not proof either date is an install. No observed matched population is empty; if it were, the grid would retain0 counts andNULL rates.

### Ordered arithmetic decomposition

For native rates NL/NR and common rates CL/CR:

`NL−NR = (NL−CL) + (CL−CR) + (CR−NR)`.

The first/last terms are named left/right population components; the middle is a common-population anchor-rule contrast, or calendar-rule contrast for calendar controls. This is an ordered accounting identity. Other bridge orders could allocate composition differently; no component is a causal effect. All117 comparison identities reconcile within rate tolerance.

| Basis / pair | Definition | N | Native gap pp | Left population pp | Common anchor pp | Right population pp |
| --- | --- | --- | --- | --- | --- | --- |
| reported A-C | Observed | 1 | 5.727544 | 0.000000 | 0.047048 | 5.680496 |
| reported A-C | Observed | 7 | -1.818375 | 0.000000 | -0.025013 | -1.793363 |
| reported A-C | Observed | 30 | -0.793284 | 0.000000 | -0.067499 | -0.725785 |
| reported A-C | Engagement | 1 | 5.515333 | 0.000000 | 0.047048 | 5.468285 |
| reported A-C | Engagement | 7 | -1.136259 | 0.000000 | -0.025013 | -1.111246 |
| reported A-C | Engagement | 30 | -1.052989 | 0.000000 | -0.067499 | -0.985489 |
| reported A-C | Gameplay | 1 | 5.379570 | 0.000000 | 0.047048 | 5.332522 |
| reported A-C | Gameplay | 7 | -1.172485 | 0.000000 | -0.025013 | -1.147472 |
| reported A-C | Gameplay | 30 | -1.052989 | 0.000000 | -0.067499 | -0.985489 |
| UTC A-C | Observed | 1 | 6.850401 | 0.000000 | 0.048088 | 6.802312 |
| UTC A-C | Observed | 7 | -0.738550 | 0.000000 | -0.025504 | -0.713046 |
| UTC A-C | Observed | 30 | -0.874084 | 0.000000 | -0.103806 | -0.770278 |
| UTC A-C | Engagement | 1 | 6.392809 | 0.000000 | 0.048088 | 6.344720 |
| UTC A-C | Engagement | 7 | -0.222760 | 0.000000 | 0.000000 | -0.222760 |
| UTC A-C | Engagement | 30 | -1.006724 | 0.000000 | -0.103806 | -0.902917 |
| UTC A-C | Gameplay | 1 | 6.341010 | 0.000000 | 0.048088 | 6.292922 |
| UTC A-C | Gameplay | 7 | -0.259522 | 0.000000 | 0.000000 | -0.259522 |
| UTC A-C | Gameplay | 30 | -0.997893 | 0.000000 | -0.103806 | -0.894087 |
| UTC A-B | Observed | 1 | 1.910672 | 0.052872 | 0.024114 | 1.833686 |
| UTC A-B | Observed | 7 | -0.619693 | 0.084086 | 0.000000 | -0.703778 |
| UTC A-B | Observed | 30 | -0.092427 | -0.005859 | 0.000000 | -0.086568 |
| UTC A-B | Engagement | 1 | 1.770429 | 0.064630 | 0.024114 | 1.681685 |
| UTC A-B | Engagement | 7 | -0.276752 | 0.086591 | 0.000000 | -0.363344 |
| UTC A-B | Engagement | 30 | -0.113404 | -0.004706 | 0.000000 | -0.108697 |
| UTC A-B | Gameplay | 1 | 1.752110 | 0.064978 | 0.024114 | 1.663018 |
| UTC A-B | Gameplay | 7 | -0.256433 | 0.086748 | 0.000000 | -0.343181 |
| UTC A-B | Gameplay | 30 | -0.113404 | -0.004706 | 0.000000 | -0.108697 |
| UTC B-C | Observed | 1 | 4.939729 | -0.054872 | -0.987570 | 5.982172 |
| UTC B-C | Observed | 7 | -0.118857 | 0.023384 | 0.724506 | -0.866748 |
| UTC B-C | Observed | 30 | -0.781657 | 0.217916 | 0.127259 | -1.126832 |
| UTC B-C | Engagement | 1 | 4.622380 | -0.044852 | -0.698110 | 5.365342 |
| UTC B-C | Engagement | 7 | 0.053993 | -0.012690 | 0.489042 | -0.422359 |
| UTC B-C | Engagement | 30 | -0.893320 | 0.179992 | 0.076355 | -1.149667 |
| UTC B-C | Gameplay | 1 | 4.588900 | -0.044592 | -0.681083 | 5.314575 |
| UTC B-C | Gameplay | 7 | -0.003089 | -0.011566 | 0.452817 | -0.444339 |
| UTC B-C | Gameplay | 30 | -0.884489 | 0.179992 | 0.076355 | -1.140837 |


Example reported A/C D1 O: **+5.727544 =0 +0.047048 +5.680496 pp**. UTC B/C D1 O: **+4.939729 =−0.054872 −0.987570 +5.982172 pp**. Three-way components use their own intersection, not pairwise rates. Quality/boundary rows compare nested populations under the same anchor rule and have zero middle component by design.

### Calendar controls on identical IDs

| Anchor | N | Same IDs | O retained reported/UTC | E retained reported/UTC | G retained reported/UTC | O calendar-rule gap pp |
| --- | --- | --- | --- | --- | --- | --- |
| A | 1 | 4159 | 904 / 973 | 746 / 804 | 736 / 799 | -1.659053 |
| A | 7 | 3921 | 223 / 233 | 194 / 201 | 192 / 199 | -0.255037 |
| A | 30 | 2890 | 61 / 61 | 45 / 49 | 45 / 49 | 0.000000 |
| C | 1 | 14615 | 2219 / 2418 | 1696 / 1891 | 1681 / 1881 | -1.361615 |
| C | 7 | 14040 | 947 / 938 | 743 / 751 | 741 / 749 | 0.064103 |
| C | 30 | 11324 | 314 / 338 | 280 / 306 | 280 / 305 | -0.211939 |


For C D1, reported/UTC common-ID counts2,219/2,418 on14,615 IDs give reported−UTC **−1.361615 pp**; D7+0.064103, D30−0.211939. This contrasts calendar-specific target dates and first-observation dates while holding IDs fixed. It is not a mixed-calendar calculation: each numerator uses its own consistent anchor/activity basis. Native calendar gaps additionally contain membership-window changes. Comparing reported A with UTC B directly would confound bases and is not done.

### First-touch inversion and boundary diagnostics

B native retains34,128 absolute inversion events affecting3,975 source IDs overall; the eligible subset differs byN. Declared exclusion sensitivity:

| N | Native B eligible | Excluded inversion IDs | Remaining IDs | O retained / rate | E retained / rate | G retained / rate |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5888 | 3847 | 2041 | 356 / 17.442430% | 288 / 14.110730% | 285 / 13.963743% |
| 7 | 5608 | 3650 | 1958 | 146 / 7.456588% | 113 / 5.771195% | 111 / 5.669050% |
| 30 | 4312 | 2762 | 1550 | 39 / 2.516129% | 34 / 2.193548% | 34 / 2.193548% |


Removing3,847/3,650/2,762 eligible inversion IDs leaves2,041/1,958/1,550. O rates become17.442430/7.456588/2.516129%, compared with native21.484375/6.562054/2.203154. Native-minus-no-inversion gaps are+4.041945/−0.894534/−0.312975 pp. This changes composition dramatically and is not a corrected ground-truth estimate or a causal anomaly effect. No records are altered.

Boundary diagnostic rates below use UTC dates on both sides; broad native diagnostic populations include additional edge anchors/targets without full-day assurance:

| Anchor | N | Strict IDs | Boundary-diagnostic IDs | O strict / boundary rates % | E strict / boundary % | G strict / boundary % |
| --- | --- | --- | --- | --- | --- | --- |
| A | 1 | 4159 | 4234 | 23.395047 / 23.311290 | 19.331570 / 19.296174 | 19.211349 / 19.178082 |
| A | 7 | 3921 | 3979 | 5.942362 / 5.855743 | 5.126243 / 5.051520 | 5.075236 / 5.001257 |
| A | 30 | 2890 | 2951 | 2.110727 / 2.067096 | 1.695502 / 1.660454 | 1.695502 / 1.660454 |
| B | 1 | 5888 | 6003 | 21.484375 / 21.439280 | 17.561141 / 17.574546 | 17.459239 / 17.474596 |
| B | 7 | 5608 | 5715 | 6.562054 / 6.666667 | 5.402996 / 5.406824 | 5.331669 / 5.336833 |
| B | 30 | 4312 | 4426 | 2.203154 / 2.214189 | 1.808905 / 1.807501 | 1.808905 / 1.807501 |
| C | 1 | 14615 | 15052 | 16.544646 / 17.167154 | 12.938762 / 13.619453 | 12.870339 / 13.553016 |
| C | 7 | 14040 | 14455 | 6.680912 / 7.353857 | 5.349003 / 5.991007 | 5.334758 / 5.977171 |
| C | 30 | 11324 | 11764 | 2.984811 / 3.077185 | 2.702225 / 2.788167 | 2.693395 / 2.779667 |


Relative to strict UTC, broad native adds A75/58/61, B115/107/114 and C437/415/440 IDs forD1/D7/D30. On strict IDs the boundary-rule common rates are identical by construction; native differences come from eligible-window composition. The boundary diagnostic is not evidence that excluded days are complete or incomplete, nor that interior days provide full behavioral capture.

### Validation, synthetic cases and limits of checks

**4,735 local assertions PASS;0 FAIL, including 24 synthetic assertions and53 prior SQL/CSV fingerprint checks.** Exact keys/counts/categories; rates and arithmetic use rel_tol1e-12/abs_tol1e-14. Checks include declared288-row grid, unique keys, bounds, G<=E<=O and identical common denominators; common counts/returns are subsets of native by SQL predicates and aggregate bounds; matched counts/rates agree; source/anchor diagnostics reconcile to SQL22; reported A/C mature dates/IDs reconcile to CSV22 and reported C native to CSV24/25. All mature denominators exclude immature IDs before returns are counted.

| Check | Expected | Actual | Status |
| --- | --- | --- | --- |
| output rows | 288 | 288 | PASS |
| unique composite keys | 288 | 288 | PASS |
| full declared grid | True | True | PASS |
| diagnostic payloads | 1 | 1 | PASS |
| CSV22 total_ids | 15175 | 15175 | PASS |
| CSV22 ids_with_first_open | 4319 | 4319 | PASS |
| CSV22 ids_with_repeated_first_open | 3 | 3 | PASS |
| CSV22 ids_with_earliest_first_open_ties | 0 | 0 | PASS |
| CSV22 ids_missing_valid_first_touch | 0 | 0 | PASS |
| CSV22 ids_inconsistent_first_touch | 0 | 0 | PASS |
| CSV22 inversion_ids | 3975 | 3975 | PASS |
| CSV22 inversion_events | 34128 | 34128 | PASS |
| CSV22 ids_activity_before_open_timestamp | 3598 | 3598 | PASS |
| CSV22 A eligible_ids | 4319 | 4319 | PASS |
| CSV22 A missing_ids | 10856 | 10856 | PASS |
| CSV22 A before_reported_window | 0 | 0 | PASS |
| CSV22 A within_reported_window | 4319 | 4319 | PASS |
| CSV22 A after_reported_window | 0 | 0 | PASS |
| CSV22 C eligible_ids | 15175 | 15175 | PASS |
| CSV22 C missing_ids | 0 | 0 | PASS |
| CSV22 C before_reported_window | 0 | 0 | PASS |
| CSV22 C within_reported_window | 15175 | 15175 | PASS |
| CSV22 C after_reported_window | 0 | 0 | PASS |
| CSV22 B eligible_ids | 15175 | 15175 | PASS |
| CSV22 B missing_ids | 0 | 0 | PASS |
| CSV22 B before_reported_window | 9086 | 9086 | PASS |
| CSV22 B within_reported_window | 6078 | 6078 | PASS |
| CSV22 B after_reported_window | 11 | 11 | PASS |
| total events | 5700000 | 5700000 | PASS |
| UTC daily count | 115 | 115 | PASS |
| UTC first date | 2018-06-12 | 2018-06-12 | PASS |
| UTC last date | 2018-10-04 | 2018-10-04 | PASS |
| calendar offsets | 0/+1 day distribution | matched | PASS |
| invalid_event_timestamp_events | 0 | 0 | PASS |
| invalid_touch_timestamp_events | 0 | 0 | PASS |
| invalid_reported_date_events | 0 | 0 | PASS |
| comparison rows | 117 | 117 | PASS |
| comparison unique keys | 117 | 117 | PASS |
| comparison roundtrip rows | 117 | 117 | PASS |
| CSV23 cohort count | 114 | 114 | PASS |
| CSV23 total membership | 15175 | 15175 | PASS |
| CSV24 cohort row count | 1026 | 1026 | PASS |
| CSV25 matrix row count | 10602 | 10602 | PASS |
| CSV25 summary row count | 186 | 186 | PASS |


Synthetic cases cover different anchors for one ID, different native sets, matched dates, repeated events, exactD7 excludingD6/D8, maturezero, empty intersection/rateNULL, before-window and anomalous1970 first-touch, missing anchor, immature exclusion from denominator, exact mature boundary, reported-vs-UTC return contrast, absolute inversion on the same UTC date, consistency conflicts, minimum-date first_open ties, E/G returns without D0 condition and ordered arithmetic reconciliation. All24 assertions pass. Source snapshot has no ties/invalid fields and all288 populations are nonempty, so those paths are synthetic/structural only. No raw individual histories are exported/reprocessed locally, and aggregate checks do not prove identity stability or full capture.

```json
{
  "expected/actual": 44,
  "keys": 288,
  "bounds": 288,
  "cohort bounds": 288,
  "inversion bounds": 288,
  "rate formula": 288,
  "explicit anomaly exclusion": 9,
  "O E G shared denominator": 864,
  "O E G nesting": 864,
  "CSV22 reported maturity": 18,
  "CSV24 exact baseline": 27,
  "CSV24 rate baseline": 9,
  "UTC daily reconcile": 1,
  "UTC dates and extrema": 115,
  "anchor category reconcile": 15,
  "calendar control denominators": 36,
  "calendar subset": 36,
  "common identical denominators": 171,
  "common subset bounds": 171,
  "matched identical returns": 72,
  "matched subset": 72,
  "anomaly subset exact exclusion": 9,
  "threeway subset pair": 54,
  "boundary native subset": 27,
  "decomposition reconciliation": 117,
  "comparison common denominator": 117,
  "synthetic different anchors": 1,
  "synthetic different natives": 1,
  "synthetic empty common": 1,
  "synthetic repeated events": 1,
  "synthetic matched dates": 1,
  "synthetic exact day": 1,
  "synthetic mature zero": 1,
  "synthetic empty denominator NULL": 1,
  "synthetic first touch before window": 1,
  "synthetic anomalous first touch": 1,
  "synthetic immature": 1,
  "synthetic maturity exact boundary": 1,
  "synthetic UTC vs reported": 1,
  "synthetic inversion same date": 1,
  "synthetic decomposition": 3,
  "synthetic no D0 E G requirement": 1,
  "synthetic first_open tie": 1,
  "allowlists unchanged": 1,
  "prior SQL CSV immutable": 53,
  "synthetic calendar return contrast": 1,
  "synthetic immature denominator exclusion": 1,
  "synthetic NULL anchor exclusion": 1,
  "synthetic absolute inversion exclusion": 1,
  "synthetic first_touch consistency": 1,
  "comparison CSV roundtrip": 117,
  "relative zero policy": 234,
  "CSV24 cohort aggregation baseline": 9,
  "CSV25 summary baseline": 9
}
```

### Baseline recommendation and model contract

**Retain C reported First Observed Activity as the baseline.** It exactly reconciles to SQL24 and preserves the established reported activity calendar and common O membership. Small common-population A/C differences, calendar/window sensitivity and first-touch quality flags do not justify replacing the baseline with a confirmed installation anchor; none is confirmed. A and B remain labelled sensitivity/diagnostic definitions with their populations, bases and limitations explicit.

PowerBI (documentation only): composite key must include basis/scenario/group/anchor/definition/N; overlapping native/pairwise/three-way/matched/calendar/quality populations cannot be added. Rates and mature_cohort_count are nonadditive across scenarios/groups/anchors/horizons; choose one valid combination and show counts. A/C reported and all UTC comparisons must remain separate. ComparisonCSV provides accounting components, not additive effects across rows. The diagnostics_json cell is metadata, not a fact-table dimension or repeated observation. No PowerBI artifact/DAX execution is created.

### Execution receipt

Mandatory successful same-text Dry Run and **one real analytical SELECT**, existing runner/project/ADC/location, SELECT gate, bounded suffix,1GiB cap, cache disabled and fail-closed intent log unchanged. Source compressed to joint date cells, then unique user-day histories reused across declared slots. ComparisonCSV and all extra arithmetic are local.

- Estimate/actual processed **435,089,198 bytes (0.405208392 GiB)** <=1GiB.
- Billed volume **435,159,040 bytes**, not a monetary-charge assertion.
- Job `REDACTED_EXECUTION_ID`; completion2026-12-08 09:33:51 UTC /11:33:51 Asia/Nicosia.
- Aggregate-only existing export_results to /tmp; validated then copied to requested paths; no IDs/individual assignments.

```jsonl
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "26_retention_sensitivity.sql", "estimated_bytes": 435089198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "26_retention_sensitivity.sql", "estimated_bytes": 435089198, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "execution_submitting"}
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "26_retention_sensitivity.sql", "estimated_bytes": 435089198, "actual_bytes_processed": 435089198, "actual_bytes_billed": 435159040, "job_id": "REDACTED_EXECUTION_ID", "status": "execution_succeeded"}
```

**Requires Validation** remains: unknown selection/fixed50,000 rows/day, obfuscation, partial boundary-day risk, incomplete capture, identity stability, unknown reported timezone and left/right censoring. UTC interior windows do not certify completeness. Absolute inversions and formal timestamp validity are distinct from calendar-date offsets. No population, installation-retention, churn, causal or corrected-ground-truth claim. Prior SQL/CSV/findings, Phase1, infrastructure, dependencies, cloud settings/billing unchanged; no PowerBI files or commit/push. **Step6 Validation & Documentation not started.**

Final verification: **22 existing mock safety-control tests PASS**. Documented local validation reproduces all4,735 assertions and a byte-identical comparison CSV. Relative file links in the four updated documents resolve, Step5 evidence fingerprints match and prior report finding blocks F01–F51 remain verbatim. git diff --check passes. These safety/document checks are separate from the4,735 analytical assertions. Only the seven requested files were added/modified.

### Step5 evidence fingerprints

- `sql/phase2/26_retention_sensitivity.sql`: `e40deb3ba9089928d2ed44a7dd66a2c654c1f88c045206b46eaa6fce9e1a6350`
- `data/processed/phase2/26_retention_sensitivity.csv`: `cfead13d77bb26f0f553a7004571e327276f7e1ac0e3a9217194d7486098a4e3`
- `data/processed/phase2/26_retention_sensitivity_comparison.csv`: `4597604161fb4bf820074bad7d8d64c6f1f7d9c82f5b5b49156b14247a08a4fd`
- `sql/phase2/22_cohort_anchor_validation.sql`: `4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f`
- `data/processed/phase2/22_cohort_anchor_validation.csv`: `d326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541`
- `sql/phase2/23_cohort_construction.sql`: `6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49`
- `data/processed/phase2/23_cohort_construction.csv`: `5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93`
- `sql/phase2/24_cohort_retention.sql`: `52f5afe4d71986dc6c4f23ce4a2b695944fd5bbaa3c44ddb284642da8764580e`
- `unavailable:24_cohort_retention.csv`: `cb55a7effb7207fb54ee5f5f872584db1a53d3a7ff223558c61382b4bd750362`
- `data/processed/phase2/24_cohort_retention_summary.csv`: `11b8015510ad485fb1ae056dc6ca35d79688a8bd2ac00d627958f892cc321ec8`
- `sql/phase2/25_retention_matrix.sql`: `dea669386ac34a3531b10d7075751ed6fc5b0b9c891507873f359f8197b7476c`
- `data/processed/phase2/25_retention_curve_summary.csv`: `6d2375faa9d52a95c5b02fbac6570bf023a89a3409db7145e22dc13b40faaf2b`
- `unavailable:25_retention_matrix.csv`: `870a4fc065b27af288292b9b89b907d8f1f714a302c56c730f240fa17ff03945`

### Step5 reproducible local validation and comparison generation

Run from repository root with existing .venv; writes only /tmp, no cloud requests.

```python
import csv,json,math,hashlib,re
from pathlib import Path
from datetime import date,timedelta,datetime,timezone
from collections import Counter,defaultdict
csv.field_size_limit(10_000_000);base=Path('data/processed/phase2');checks=Counter();recs=[]
def ck(g,c):
 checks[g]+=1
 assert c,(g,checks[g])
def expected(name,e,a):ck('expected/actual',e==a);recs.append([name,e,a,'PASS'])
def close(a,b):return a is b if a is None or b is None else math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-14)
def read(n):return list(csv.DictReader(next(base.glob(n+'_*')).open()))
rows=list(csv.DictReader((base/'26_retention_sensitivity.csv').open()))
keycols=['calendar_basis','population_scenario','comparison_group','anchor_definition','activity_definition','day_n']
for r in rows:
 for k in ['day_n','mature_cohort_count','eligible_users','retained_users','eligible_touch_inversion_ids']:r[k]=int(r[k])
 r['weighted_retention']=None if r['weighted_retention']=='' else float(r['weighted_retention'])
key=lambda r:tuple(r[k] for k in keycols);L={key(r):r for r in rows}
get=lambda b,s,g,a,t,n:L[b,s,g,a,t,n]
slots=[['reported', 'native', 'native', 'A', 'a_reported', 'rA'], ['reported', 'native', 'native', 'C', 'c_reported', 'rC'], ['reported', 'pairwise_common', 'A-C', 'A', 'a_reported', 'rA AND rC'], ['reported', 'pairwise_common', 'A-C', 'C', 'c_reported', 'rA AND rC'], ['reported', 'matched_dates', 'A-C', 'A', 'a_reported', 'rA AND rC AND a_reported = c_reported'], ['reported', 'matched_dates', 'A-C', 'C', 'c_reported', 'rA AND rC AND a_reported = c_reported'], ['UTC', 'native', 'native', 'A', 'a_utc', 'uA'], ['UTC', 'native', 'native', 'B', 'b_utc', 'uB'], ['UTC', 'native', 'native', 'C', 'c_utc', 'uC'], ['UTC', 'pairwise_common', 'A-C', 'A', 'a_utc', 'uA AND uC'], ['UTC', 'pairwise_common', 'A-C', 'C', 'c_utc', 'uA AND uC'], ['UTC', 'matched_dates', 'A-C', 'A', 'a_utc', 'uA AND uC AND a_utc = c_utc'], ['UTC', 'matched_dates', 'A-C', 'C', 'c_utc', 'uA AND uC AND a_utc = c_utc'], ['UTC', 'pairwise_common', 'A-B', 'A', 'a_utc', 'uA AND uB'], ['UTC', 'pairwise_common', 'A-B', 'B', 'b_utc', 'uA AND uB'], ['UTC', 'matched_dates', 'A-B', 'A', 'a_utc', 'uA AND uB AND a_utc = b_utc'], ['UTC', 'matched_dates', 'A-B', 'B', 'b_utc', 'uA AND uB AND a_utc = b_utc'], ['UTC', 'pairwise_common', 'B-C', 'B', 'b_utc', 'uB AND uC'], ['UTC', 'pairwise_common', 'B-C', 'C', 'c_utc', 'uB AND uC'], ['UTC', 'matched_dates', 'B-C', 'B', 'b_utc', 'uB AND uC AND b_utc = c_utc'], ['UTC', 'matched_dates', 'B-C', 'C', 'c_utc', 'uB AND uC AND b_utc = c_utc'], ['UTC', 'three_way_common', 'A-B-C', 'A', 'a_utc', 'uA AND uB AND uC'], ['UTC', 'three_way_common', 'A-B-C', 'B', 'b_utc', 'uA AND uB AND uC'], ['UTC', 'three_way_common', 'A-B-C', 'C', 'c_utc', 'uA AND uB AND uC'], ['reported', 'calendar_common', 'A_calendar', 'A', 'a_reported', 'rA AND uA'], ['UTC', 'calendar_common', 'A_calendar', 'A', 'a_utc', 'rA AND uA'], ['reported', 'calendar_common', 'C_calendar', 'C', 'c_reported', 'rC AND uC'], ['UTC', 'calendar_common', 'C_calendar', 'C', 'c_utc', 'rC AND uC'], ['UTC', 'no_touch_inversion', 'B_quality', 'B', 'b_utc', 'uB AND inversion_events = 0'], ['UTC_boundary_diagnostic', 'native', 'native', 'A', 'a_utc', 'wA'], ['UTC_boundary_diagnostic', 'native', 'native', 'B', 'b_utc', 'wB'], ['UTC_boundary_diagnostic', 'native', 'native', 'C', 'c_utc', 'wC']];defs=['Observed','Engagement','Gameplay'];ns=[1,7,30]
expected('output rows',288,len(rows));expected('unique composite keys',288,len(L));expected('full declared grid',True,set(L)=={tuple(s[:4])+(a,n) for s in slots for a in defs for n in ns})
D=json.loads(next(r['diagnostics_json'] for r in rows if r['diagnostics_json']));expected('diagnostic payloads',1,sum(bool(r['diagnostics_json']) for r in rows))
for r in rows:
 ck('keys',all(r[k] is not None and r[k]!='' for k in keycols))
 ck('bounds',0<=r['retained_users']<=r['eligible_users']<=15175)
 ck('cohort bounds',0<=r['mature_cohort_count']<=r['eligible_users'])
 ck('inversion bounds',0<=r['eligible_touch_inversion_ids']<=r['eligible_users'])
 if r['eligible_users']==0:ck('empty NULL',r['weighted_retention'] is None and r['retained_users']==r['mature_cohort_count']==0)
 else:ck('rate formula',0<=r['weighted_retention']<=1 and close(r['weighted_retention'],r['retained_users']/r['eligible_users']))
 if r['population_scenario']=='no_touch_inversion':ck('explicit anomaly exclusion',r['eligible_touch_inversion_ids']==0)
for b,s,g,a,_,_ in L:
 for n in ns:
  q={t:get(b,s,g,a,t,n) for t in defs}
  ck('O E G shared denominator',len({x['eligible_users'] for x in q.values()})==1 and len({x['mature_cohort_count'] for x in q.values()})==1)
  ck('O E G nesting',q['Gameplay']['retained_users']<=q['Engagement']['retained_users']<=q['Observed']['retained_users'])
# SQL22 anchor reconciliation without exporting assignments.
p22={k:json.loads(v) for k,v in read('22')[0].items()}
for new,old in [('total_ids','total_ids'),('ids_with_first_open','ids_with_first_open'),('ids_with_repeated_first_open','ids_with_repeated_first_open'),('ids_with_earliest_first_open_ties','ids_with_earliest_first_open_ties'),('ids_missing_valid_first_touch','ids_missing_valid_first_touch'),('ids_inconsistent_first_touch','ids_with_inconsistent_first_touch'),('inversion_ids','first_touch_absolute_inversion_ids'),('inversion_events','first_touch_absolute_inversion_events'),('ids_activity_before_open_timestamp','ids_activity_before_first_open_timestamp')]:expected('CSV22 '+new,p22['diagnostics'][old],D['users'][new])
for a,b in [('A','reported'),('C','reported'),('B','UTC')]:
 x=next(x for x in D['anchors'] if x['anchor_definition']==a and x['calendar_basis']==b);old=next(x for x in p22['anchor_summary'] if x['anchor']==a)
 for new,oldk in [('eligible_ids','eligible_ids'),('missing_ids','missing_ids'),('before_reported_window','before_period_ids'),('within_reported_window','within_period_ids'),('after_reported_window','after_period_ids')]:expected('CSV22 '+a+' '+new,old[oldk],x[new])
for a in 'AC':
 for n in ns:
  old=next(x for x in p22['maturity'] if x['anchor']==a and x['day_n']==n)
  for t in defs:
   x=get('reported','native','native',a,t,n);ck('CSV22 reported maturity',x['eligible_users']==old['mature_ids'] and x['mature_cohort_count']==old['mature_cohort_dates'])
p24=list(csv.DictReader((base/'24_cohort_retention_summary.csv').open()))
for n in ns:
 for t in defs:
  old=next(x for x in p24 if x['maturity_scenario']=='horizon_specific' and x['activity_definition']==t and int(x['day_n'])==n);r=get('reported','native','native','C',t,n)
  for a,b in [('eligible_users','eligible_users'),('retained_users','retained_users'),('mature_cohort_count','mature_cohort_count')]:ck('CSV24 exact baseline',r[a]==int(old[b]))
  ck('CSV24 rate baseline',close(r['weighted_retention'],float(old['weighted_retention'])))
# Dataset boundary and syntactic validity diagnostics (not full-day coverage proof).
expected('total events',5700000,D['source']['total_events']);expected('UTC daily count',115,len(D['utc_daily']))
ck('UTC daily reconcile',sum(x['event_count'] for x in D['utc_daily'])==5700000)
for x in D['utc_daily']:ck('UTC dates and extrema',x['min_timestamp'][:10]==x['utc_date']==x['max_timestamp'][:10] and x['min_timestamp']<=x['max_timestamp'])
expected('UTC first date','2018-06-12',D['utc_daily'][0]['utc_date']);expected('UTC last date','2018-10-04',D['utc_daily'][-1]['utc_date'])
expected('calendar offsets',[{'utc_minus_reported_days':0,'events':3764482},{'utc_minus_reported_days':1,'events':1935518}],D['calendar_offsets'])
for k in ['invalid_event_timestamp_events','invalid_touch_timestamp_events','invalid_reported_date_events']:expected(k,0,D['source'][k])
for x in D['anchors']:
 ck('anchor category reconcile',x['eligible_ids']+x['missing_ids']==15175)
 ck('anchor category reconcile',sum(x[k] for k in ['before_reported_window','within_reported_window','after_reported_window'])==x['eligible_ids'])
 ck('anchor category reconcile',sum(x[k] for k in ['before_strict_utc_window','within_strict_utc_window','after_strict_utc_window'])==x['eligible_ids'])
for r in rows:
 b,s,g,a,t,n=key(r)
 if s in ['pairwise_common','matched_dates','three_way_common']:
  members=g.split('-');counts=[get(b,s,g,z,t,n) for z in members]
  ck('common identical denominators',len({x['eligible_users'] for x in counts})==1)
  nat=get(b,'native','native',a,t,n);ck('common subset bounds',r['eligible_users']<=nat['eligible_users'] and r['retained_users']<=nat['retained_users'] and r['eligible_touch_inversion_ids']<=nat['eligible_touch_inversion_ids'])
  if s=='matched_dates':
   ck('matched identical returns',len({x['retained_users'] for x in counts})==1 and all(close(x['weighted_retention'],counts[0]['weighted_retention']) for x in counts))
   pair=get(b,'pairwise_common',g,a,t,n);ck('matched subset',r['eligible_users']<=pair['eligible_users'])
  if s=='three_way_common':
   for pair in ['A-C','A-B','B-C']:
    if a in pair:ck('threeway subset pair',r['eligible_users']<=get(b,'pairwise_common',pair,a,t,n)['eligible_users'])
 elif s=='calendar_common':
  alt='UTC' if b=='reported' else 'reported';other=get(alt,s,g,a,t,n);ck('calendar control denominators',r['eligible_users']==other['eligible_users']);ck('calendar subset',r['eligible_users']<=get(b,'native','native',a,t,n)['eligible_users'])
 elif s=='no_touch_inversion':
  nat=get('UTC','native','native','B',t,n);ck('anomaly subset exact exclusion',r['eligible_users']==nat['eligible_users']-nat['eligible_touch_inversion_ids'] and r['retained_users']<=nat['retained_users'])
 elif b=='UTC_boundary_diagnostic':ck('boundary native subset',r['eligible_users']>=get('UTC','native','native',a,t,n)['eligible_users'])
# Local comparisons: a chosen ordered bridge decomposition, never a causal effect.
# NL-NR = (NL-CL) + (CL-CR) + (CR-NR).
comparisons=[]
def compare(kind,basis,group,t,n,nl,nr,cl,cr,ml=None,mr=None):
 def diff(x,y):return None if x is None or y is None else 100*(x-y)
 NL,NR,CL,CR=[x['weighted_retention'] for x in [nl,nr,cl,cr]]
 d={'comparison_type':kind,'calendar_basis':basis,'comparison_group':group,'activity_definition':t,'day_n':n,'left_anchor':nl['anchor_definition'],'right_anchor':nr['anchor_definition'],
 'native_left_eligible':nl['eligible_users'],'native_right_eligible':nr['eligible_users'],'common_left_eligible':cl['eligible_users'],'common_right_eligible':cr['eligible_users'],'excluded_left_from_native':nl['eligible_users']-cl['eligible_users'],'excluded_right_from_native':nr['eligible_users']-cr['eligible_users'],
 'native_left_retained':nl['retained_users'],'native_right_retained':nr['retained_users'],'common_left_retained':cl['retained_users'],'common_right_retained':cr['retained_users'],
 'native_left_rate':NL,'native_right_rate':NR,'common_left_rate':CL,'common_right_rate':CR,
 'native_difference_pp':diff(NL,NR),'common_difference_pp':diff(CL,CR),'absolute_native_difference_pp':None if diff(NL,NR) is None else abs(diff(NL,NR)),'absolute_common_difference_pp':None if diff(CL,CR) is None else abs(diff(CL,CR)),
 'native_relative_difference':None if NR is None or NR==0 or NL is None else (NL-NR)/NR,'common_relative_difference':None if CR is None or CR==0 or CL is None else (CL-CR)/CR,
 'left_population_component_pp':diff(NL,CL),'anchor_or_calendar_component_pp':diff(CL,CR),'right_population_component_pp':diff(CR,NR),
 'matched_eligible':None if ml is None else ml['eligible_users'],'matched_left_retained':None if ml is None else ml['retained_users'],'matched_right_retained':None if mr is None else mr['retained_users'],'matched_difference_pp':None if ml is None else diff(ml['weighted_retention'],mr['weighted_retention'])}
 comps=[d[k] for k in ['left_population_component_pp','anchor_or_calendar_component_pp','right_population_component_pp']]
 d['decomposition_sum_pp']=None if any(x is None for x in comps) else sum(comps)
 ck('decomposition reconciliation',close(d['decomposition_sum_pp'],d['native_difference_pp']))
 ck('comparison common denominator',cl['eligible_users']==cr['eligible_users'])
 comparisons.append(d)
for b,pairs in [('reported',['A-C']),('UTC',['A-C','A-B','B-C'])]:
 for group in pairs:
  a,z=group.split('-')
  for t in defs:
   for n in ns:
    compare('pairwise',b,group,t,n,get(b,'native','native',a,t,n),get(b,'native','native',z,t,n),get(b,'pairwise_common',group,a,t,n),get(b,'pairwise_common',group,z,t,n),get(b,'matched_dates',group,a,t,n),get(b,'matched_dates',group,z,t,n))
for group in ['A-C','A-B','B-C']:
 a,z=group.split('-')
 for t in defs:
  for n in ns:compare('three_way','UTC',group,t,n,get('UTC','native','native',a,t,n),get('UTC','native','native',z,t,n),get('UTC','three_way_common','A-B-C',a,t,n),get('UTC','three_way_common','A-B-C',z,t,n))
for a in 'AC':
 for t in defs:
  for n in ns:compare('calendar_control','reported_vs_UTC',a+'_calendar',t,n,get('reported','native','native',a,t,n),get('UTC','native','native',a,t,n),get('reported','calendar_common',a+'_calendar',a,t,n),get('UTC','calendar_common',a+'_calendar',a,t,n))
for t in defs:
 for n in ns:
  native=get('UTC','native','native','B',t,n);clean=get('UTC','no_touch_inversion','B_quality','B',t,n)
  compare('touch_inversion_exclusion','UTC','B_quality',t,n,native,clean,clean,clean)
for a in 'ABC':
 for t in defs:
  for n in ns:
   strict=get('UTC','native','native',a,t,n);wide=get('UTC_boundary_diagnostic','native','native',a,t,n)
   compare('boundary_window','UTC_strict_vs_boundary',a+'_window',t,n,strict,wide,strict,strict)
expected('comparison rows',117,len(comparisons));expected('comparison unique keys',117,len({tuple(x[k] for k in ['comparison_type','calendar_basis','comparison_group','activity_definition','day_n']) for x in comparisons}))
# Independent synthetic membership/return model.
def eligible(anchor,n,lo,hi):return anchor is not None and lo<=anchor and anchor+timedelta(days=n)<=hi
lo=date(2018,6,13);hi=date(2018,10,2)
ck('synthetic different anchors',eligible(lo,7,lo,hi) and eligible(lo+timedelta(days=2),7,lo,hi) and lo+timedelta(days=7)!=lo+timedelta(days=9))
na={'u','v'};nb={'u','w'};ck('synthetic different natives',na&nb=={'u'} and na!=nb)
ck('synthetic empty common',not (na&{'z'}))
def rate(ids,anchors,events,n):
 den=len(ids)
 count=sum(any(d==anchors[u]+timedelta(days=n) for x,d in set(events) if x==u) for u in ids)
 return count,None if den==0 else count/den
anchors={'u':lo};ev=[('u',lo+timedelta(days=7))]*4
ck('synthetic repeated events',rate({'u'},anchors,ev,7)==(1,1))
ck('synthetic matched dates',rate({'u'},anchors,ev,7)==rate({'u'},{'u':lo},ev,7))
ck('synthetic exact day',rate({'u'},anchors,[('u',lo+timedelta(days=6)),('u',lo+timedelta(days=8))],7)==(0,0))
ck('synthetic mature zero',rate({'u'},anchors,[],7)==(0,0))
ck('synthetic empty denominator NULL',rate(set(),{},[],7)==(0,None))
ck('synthetic first touch before window',not eligible(lo-timedelta(days=1),1,lo,hi))
ck('synthetic anomalous first touch',not eligible(date(1970,2,8),1,lo,hi))
ck('synthetic immature',not eligible(hi,1,lo,hi))
ck('synthetic maturity exact boundary',eligible(hi-timedelta(days=30),30,lo,hi) and not eligible(hi-timedelta(days=29),30,lo,hi))
ck('synthetic UTC vs reported',date(2018,6,13)!=date(2018,6,12) and rate({'u'},anchors,ev,7)[0]==1)
# Absolute inversion can be same-date and is not equivalent to a calendar offset.
t=datetime(2018,6,13,1,tzinfo=timezone.utc);ck('synthetic inversion same date',(t+timedelta(seconds=1))>t and (t+timedelta(seconds=1)).date()==t.date())
for NL,NR,CL,CR in [(.2,.1,.15,.13),(0,.2,0,.1),(.4,.1,.3,.2)]:ck('synthetic decomposition',close((NL-CL)+(CL-CR)+(CR-NR),NL-NR))
ck('synthetic no D0 E G requirement',rate({'u'},anchors,ev,7)==(1,1))
# Deterministic first_open tie policy reproduces SQL22 minimum valid date.
ck('synthetic first_open tie',min([date(2018,6,14),date(2018,6,13)])==lo)
s23=Path('sql/phase2/23_cohort_construction.sql').read_text();s26=Path('sql/phase2/26_retention_sensitivity.sql').read_text()
lists=lambda s:[re.findall(r"'([^']+)'",x) for x in re.findall(r'event_name IN \((.*?)\)',s,re.S)]
ck('allowlists unchanged',lists(s23)==lists(s26))
for path,digest in {'sql/phase2/07_event_parameter_inventory_sample.sql': '3864d073dff997a2e6232212019d0fa2c101b002e90b20d91d1c4b8324a3aa10', 'sql/phase2/14_numeric_parameter_quality.sql': '46e6c1bfd253f1fe107c752a5a4f27d19e325675550887f068f5ca24122da78e', 'sql/phase2/22_cohort_anchor_validation.sql': '4300505847e7e8e238682b4644d60c3c8db4a125b551bc7c821fac112836970f', 'sql/phase2/15_daily_product_metrics.sql': '9276975aca5ae4132fc07c0fa0f9c284bdc0d45644fdfec44fba37728b4d28ee', 'sql/phase2/11_duplicate_candidates.sql': '2715c528149ea078ea5890f7bd1d18d1ab1b78b13c0d9eb097a8eaff2efa88b9', 'sql/phase2/04_dataset_overview.sql': '2ab2b324bc19eeb4d3cf55b2b3e64cead49f812ce87484be274bad655645b8c1', 'sql/phase2/02_observation_period.sql': '7c9e5a1a7f6490daa7ba574adc7741b95a56d6c1ce0ccd4a7ce1898456161b54', 'sql/phase2/24_cohort_retention.sql': '52f5afe4d71986dc6c4f23ce4a2b695944fd5bbaa3c44ddb284642da8764580e', 'sql/phase2/10_timestamp_quality.sql': '397674eacdaef05f14ddd44c0aea8c4944cb3d6784ac6e982b271a1db5605084', 'sql/phase2/19_session_timeout_sensitivity.sql': 'aa4d13a137e5cbf2c67b917b85463b1866907271cf60e3cfdfa5222c82bd8ecc', 'sql/phase2/06_nested_schema.sql': 'e0ceb33271d8e1bad02be5cf4833d0ddd3b17096281d7d53eb0bcaca2ddf163a', 'sql/phase2/17_event_gap_analysis.sql': '6b2e89088ce913450d3500a3ae129d0b58a1a70dedfdc64762e349b93e1541d5', 'sql/phase2/23_cohort_construction.sql': '6cec21bbec80d6b4f66584656f5a54e8ddf2082282dfa8cee7fd5e3fb1db6a49', 'sql/phase2/25_retention_matrix.sql': 'dea669386ac34a3531b10d7075751ed6fc5b0b9c891507873f359f8197b7476c', 'sql/phase2/03_dataset_schema.sql': '6a1a9d8e977d351d09548a8a5e6de5b00f298bba403f40262f44a505b1181e12', 'sql/phase2/09_daily_data_quality.sql': 'fcc2e74579cbd07b488dc021494a1107dc82184d46283ca69f3229991f7a5206', 'sql/phase2/21_daily_engagement_time.sql': '11aad08552316ccfb4b609bf11ae7eff060ddf06299153cc8bd24eb36d66691d', 'sql/phase2/20_daily_session_metrics.sql': 'dd2f107f61ff29aeae0a82a00fdb6ba0fece9a23829a3d6618799e0318501d38', 'sql/phase2/18_session_reconstruction.sql': '0eeee3c6e423f12fefb06d7fa1f1d28d6b60164ed8c2e88ec9cfc5859e33a0d4', 'sql/phase2/13_event_parameter_coverage.sql': '47cb4c99507d42cd1cdb93bfe602cae05081ad858200e7f9ec8375263ac3c6b4', 'sql/phase2/05_event_inventory.sql': '31beaf56e1afa99ec1cc01dfdb52ef252cf8a729e9b46af2e0a5d4d73de3487e', 'sql/phase2/12_cohort_eligibility.sql': 'd6324560b2966f5dedb01a5ed85c75b151cead462295699449bd00204fc014ac', 'sql/phase2/01_table_inventory.sql': 'cc77fcc2f140bd08322ba4c42c6db479123943eb6eb8ed4863c290ec7d1aa3f9', 'sql/phase2/16_activity_definition_comparison.sql': 'ea31054592f89a108b61cdd233d8aeabcf830fff233ebb09d2604ae9ad312325', 'sql/phase2/08_schema_consistency.sql': 'ea483f3252d14a0874b19292311a6adb2f22b58da841f8b94087707a93b991f5', 'sql/phase2/count_events_20180612.sql': '1cd5cadf4a6f7323190cafbc11107084f41894aa7bba0407ddb1afae6b12562e', 'data/processed/phase2/02_observation_period.csv': 'e0d8409c2be337ef980204de65878cc74bf7c493d783c4d4798fba0bd46b00ae', 'data/processed/phase2/04_dataset_overview.csv': '4fbe933ea515a8561bf09d8fffda7e39fafbbe754514bc65aa6ba2642ec73b36', 'data/processed/phase2/11_duplicate_candidates.csv': 'c8882c6ed9f8a65572354eed2d8977616cb46c962338d701958e404a42ca3278', 'data/processed/phase2/06_nested_schema.csv': '155d4ffc63bdfe04801b814ea1ba24a41b923defae8d578a4bd73f3c18e86a83', 'data/processed/phase2/19_session_timeout_sensitivity.csv': '020eec39cf4ede4bb3ef8f40bfc7179dd790c58df99cde31fe929d2da3daa769', 'data/processed/phase2/10_timestamp_quality.csv': '28ad02766066b18f8512072aef63e8fc6e8613c31dcd19259c0e728a29ec9b1a', 'unavailable:24_cohort_retention.csv': 'cb55a7effb7207fb54ee5f5f872584db1a53d3a7ff223558c61382b4bd750362', 'data/processed/phase2/22_cohort_anchor_validation.csv': 'd326b2e1a6b94503aee148283e97aaf9b6ca3835c703eb3f4326d53aeb36f541', 'data/processed/phase2/15_daily_product_metrics.csv': '23633b81d162b977e7ef46bffe4927e2413ce0938795dbfa12bb224679df85fc', 'unavailable:07_event_parameter_inventory_sample.csv': '0abdce35bc4bcee9b33627000b547cf4ce1807af3ecb8ee07ba854d2d9af6cf1', 'unavailable:14_numeric_parameter_quality.csv': '305ee8736daebd7e052fd2cabc9be34161da4d9b6eed5081906915e858b0d95a', 'data/processed/phase2/25_retention_curve_summary.csv': '6d2375faa9d52a95c5b02fbac6570bf023a89a3409db7145e22dc13b40faaf2b', 'unavailable:12_cohort_eligibility.csv': 'da87e94b2736d5910d7705ad5d3503180df73bebfbee67be4c0b651ebc27d6e9', 'unavailable:05_event_inventory.csv': '35009b6b174d49391824658233d4419195906d0217ad9d2a08f1de54bd102900', 'unavailable:13_event_parameter_coverage.csv': '6cf8242eb896bbc7e47f933e43df99fd95aca43010b50860a42cd9e5d632f105', 'data/processed/phase2/08_schema_consistency.csv': '6018341a0b540b4b442047ab358bb5a2c9eba472c1c02934ccbdf455251df012', 'data/processed/phase2/16_activity_definition_comparison.csv': 'd511b258da471192e41ec8f7326c308d4648c5474fad25d5b58ff7fb66feba5d', 'data/processed/phase2/01_table_inventory.csv': 'dfa23268a7863f007a48b0f48404b9ea6817ebd8d3c5677186bca55060c7a065', 'data/processed/phase2/17_event_gap_analysis.csv': 'fa232724e950e50dd0fbb589c4ebb97d32306579facd53bf3e8e9910fe025384', 'data/processed/phase2/18_session_reconstruction.csv': '23e39aacc151577b2c35ee994914597839d9a4684af8b46deb5e2d227a5fb18c', 'data/processed/phase2/24_cohort_retention_summary.csv': '11b8015510ad485fb1ae056dc6ca35d79688a8bd2ac00d627958f892cc321ec8', 'unavailable:20_daily_session_metrics.csv': 'e468acd6011a1c7d26d6293fcfa3cce426340c56f35307585db8a17dc63d894e', 'unavailable:21_daily_engagement_time.csv': '3dda2294c93fd9c9da2a9018ea54f5133d4eaaed7521bc433dee4392fc2f9675', 'data/processed/phase2/23_cohort_construction.csv': '5901bbb8f2003e294adf51f4ba26d2128d8392a771c3b84133a2d569e6647b93', 'data/processed/phase2/09_daily_data_quality.csv': 'f359f4d4daa9a17e7f2f28e3ebf60e544e42fc451a2d695f343af6f4a36492ad', 'data/processed/phase2/03_dataset_schema.csv': '88249ec5f5c78a7819cb226bb017dfc103d1f6049c85061503c68cbd675113e3', 'unavailable:25_retention_matrix.csv': '870a4fc065b27af288292b9b89b907d8f1f714a302c56c730f240fa17ff03945'}.items():ck('prior SQL CSV immutable',hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest)
with open('PUBLIC_LOCAL_ARTIFACTS/26_retention_sensitivity_comparison.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(comparisons[0]));w.writeheader();w.writerows(comparisons)
result={'assertions':sum(checks.values()),'synthetic_assertions':sum(v for k,v in checks.items() if k.startswith('synthetic')),'groups':dict(checks),'fail':0,'expected_actual':recs,'matched_rows':sum(r['population_scenario']=='matched_dates' for r in rows),'empty_output_rows':sum(r['eligible_users']==0 for r in rows)}
Path('PUBLIC_LOCAL_ARTIFACTS/step5_validation.json').write_text(json.dumps(result,indent=2));Path('PUBLIC_LOCAL_ARTIFACTS/step5_diagnostics.json').write_text(json.dumps(D,indent=2));print(json.dumps(result,indent=2))
# Additional edge models make calendar and eligibility differences explicit.
r_anchor={'u':date(2018,6,12)};u_anchor={'u':date(2018,6,13)}
ck('synthetic calendar return contrast',rate({'u'},r_anchor,[('u',date(2018,6,13))],1)==(1,1) and rate({'u'},u_anchor,[('u',date(2018,6,13))],1)==(0,0))
elig_ids={u for u,d in {'u':hi}.items() if eligible(d,1,lo,hi)}
ck('synthetic immature denominator exclusion',rate(elig_ids,{'u':hi},[('u',hi)],1)==(0,None))
ck('synthetic NULL anchor exclusion',not eligible(None,7,lo,hi))
ck('synthetic absolute inversion exclusion',t+timedelta(seconds=1)>t)
ck('synthetic first_touch consistency',min([t,t])==max([t,t]) and min([t,t+timedelta(seconds=1)])!=max([t,t+timedelta(seconds=1)]))
# CSV roundtrip and relative denominator policy are checked locally.
raw=list(csv.DictReader(open('PUBLIC_LOCAL_ARTIFACTS/26_retention_sensitivity_comparison.csv')))
expected('comparison roundtrip rows',117,len(raw))
for x,y in zip(raw,comparisons):
 ck('comparison CSV roundtrip',all(x[k]==('' if value is None else str(value)) for k,value in y.items()))
 for ratekey,relkey in [('native_right_rate','native_relative_difference'),('common_right_rate','common_relative_difference')]:ck('relative zero policy',y[relkey] is None if y[ratekey] is None or y[ratekey]==0 else y[relkey] is not None)
result={'assertions':sum(checks.values()),'synthetic_assertions':sum(v for k,v in checks.items() if k.startswith('synthetic')),'groups':dict(checks),'fail':0,'expected_actual':recs,'matched_rows':sum(r['population_scenario']=='matched_dates' for r in rows),'empty_output_rows':sum(r['eligible_users']==0 for r in rows)}
Path('PUBLIC_LOCAL_ARTIFACTS/step5_validation.json').write_text(json.dumps(result,indent=2));print('FINAL',json.dumps(result,indent=2))
# Preparation/read of all retained CSV22-25, with compatible aggregate checks.
p23=read('23');p24coh=list(csv.DictReader((base/'24_cohort_retention.csv').open()));p25=list(csv.DictReader((base/'25_retention_matrix.csv').open()));p25sum=list(csv.DictReader((base/'25_retention_curve_summary.csv').open()))
expected('CSV23 cohort count',114,len(p23));expected('CSV23 total membership',15175,sum(int(r['cohort_size']) for r in p23))
expected('CSV24 cohort row count',1026,len(p24coh));expected('CSV25 matrix row count',10602,len(p25));expected('CSV25 summary row count',186,len(p25sum))
for n in ns:
 for t in defs:
  old=[x for x in p24coh if int(x['day_n'])==n and x['activity_definition']==t and x['is_mature']=='True'];r=get('reported','native','native','C',t,n)
  ck('CSV24 cohort aggregation baseline',r['eligible_users']==sum(int(x['cohort_size']) for x in old) and r['retained_users']==sum(int(x['retained_users']) for x in old) and r['mature_cohort_count']==len(old))
  old25=next(x for x in p25sum if int(x['day_n'])==n and x['activity_definition']==t and x['maturity_scenario']=='horizon_specific')
  ck('CSV25 summary baseline',r['eligible_users']==int(old25['eligible_users']) and r['retained_users']==int(old25['retained_users']) and close(r['weighted_retention'],float(old25['weighted_retention'])))
result={'assertions':sum(checks.values()),'synthetic_assertions':sum(v for k,v in checks.items() if k.startswith('synthetic')),'groups':dict(checks),'fail':0,'expected_actual':recs,'matched_rows':sum(r['population_scenario']=='matched_dates' for r in rows),'empty_output_rows':sum(r['eligible_users']==0 for r in rows)}
Path('PUBLIC_LOCAL_ARTIFACTS/step5_validation.json').write_text(json.dumps(result,indent=2));print('FINAL_WITH_PRIOR',json.dumps(result,indent=2))
```


## Step 6 — Final Validation & Documentation (2026-12-08)

**Completed within aggregate-only local scope; Phase2.6 Completed; substantive interpretation Requires Validation.** The [final validation report](phase2_cohort_retention_validation.md) contains the expected/actual/source/status register, reproducible independent script, all requested cross-query comparisons, limits, table/column Power BI data contract and preliminary DAX templates. No unexplained material numeric discrepancies were found.

New register: **322 PASS, 0 FAIL, 7 NOT VERIFIED, 3 NOT APPLICABLE**; includes 13 boundary-model assertions and 151 checks of displayed finding-table rows. Previously documented validation blocks independently rerun as code: Step1 409, Step2 3,765, Step3 9,623, Step4 101,721, Step5 4,735 assertions, all PASS. The same generators reproduce 18/186/117 summary/comparison rows byte-for-byte; this is reproducibility, not independent event-source validation. All 18 Pearson/Spearman values are also checked by an alternate covariance/rank implementation. Existing 22 offline BigQuery safety tests PASS.

Verified comparable evidence: 114 C cohorts /15,175 IDs; D1 113/15,079, D7 107/14,494, D30 84/11,782; daily C sizes to CSV15 and O/E/G user-days to CSV15/16/20; 342 D0 counts; all 1,026 SQL24/25 cells and all 18 overlapping summaries; reported C native SQL26 baseline; all 32 membership/slot declarations and 288 sensitivity rows; matched equal returns, common denominator/subset bounds and 117 decompositions. SQL22 B provisional maturity is reconciled to UTC boundary diagnostics, not equated to strict UTC eligibility.

Raw per-ID uniqueness, cross-query membership equality and actual intersection membership remain **NOT VERIFIED independently**: SQL construction, reported diagnostics and aggregate equality cannot establish those properties without raw data. Complete capture/representativeness and Power BI runtime also remain unverified. Classic exact-day curves need not be monotone; no E/G D0 condition is introduced. Calendar maturity does not guarantee complete observation. No qualifying recorded event is not proven churn. First Observed Activity is not installation.

The consolidated contract supersedes earlier model suggestions where needed: CSV25 is the single matrix fact; CSV24 remains overlapping audit evidence. Summary facts do not support arbitrary cohort-date slicers; SQL26 lacks cohort-rate detail for unweighted means. Separate cohort/target date roles, single activity/age/scenario/calendar context, mature NULL versus zero, no fact-to-fact many-to-many joins, and no repeated-denominator summation are mandatory. DAX templates are **not tested in Power BI**.

Step6 execution receipt: **0 BigQuery SELECT, 0 Dry Runs, 0 bytes processed**. Previous SQL/CSV, infrastructure/dependencies/cloud/billing and Phase1 unchanged. F01–F55 preserved; no F56, Power BI files, commit/push or Funnel Analysis. Work stops after final report.
