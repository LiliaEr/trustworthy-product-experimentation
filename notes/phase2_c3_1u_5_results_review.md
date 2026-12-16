> Public derivative: operational paths/identifiers omitted; private evidence is unavailable as linked. Historical stage language is retained; the current intermediate checkpoint governs publication status.

# C3.1u.5 historical validation results review

2026-12-10 · Asia/Nicosia · **Analytical equivalence PASS. Finalized operational evidence PASS. Computational efficiency mixed.** All 46 retained-evidence acceptance checks pass. [JSON review — private/unavailable evidence](phase2_intermediate_publication.md) contains checksums, all checks, category deltas and clock evidence.

Only existing JSON/logs, file stats, code hashes and the user-supplied terminal timings were used. No dataset was reopened or rehashed, no SQL/tests/benchmarks rerun and no implementation or optimization changed.

## Analytical and operational acceptance

- FINALIZED.json is PASS and binds both pending receipts. Plan, validation, profile and telemetry SHA bindings match; no failure overrides. Worker exit 0, complete telemetry, no errors and empty terminal tree. The candidate PENDING_FINALIZATION status is intentional and is resolved by the final commit.
- Identical original/canonical/physical-part descriptors; 1, 968, 235 rows, 786, 432 pairs, 2, 377 metadata rows, zero duplicate groups and original/stored/historical exact mismatches. Fragment schemas/counts/commits, manifest binding, full key/NULL/JSON/numeric/reported_dates/directional semantics and original-reference roles pass as recorded. Temporal 798 comparisons/4 gap flags and the whole bucket vector match C3.1a.
- All 29 historical pre/post integrity checks PASS are recorded by the sealed worker. This review verifies those proof bindings without scanning their dataset bytes. Current fragment sizes match recorded descriptors by stat only.
- Recovery has exactly the planned first CheckpointProbe then PASS; pair bytes/mtime unchanged as recorded, no re-emission, one VALIDATED journal, cumulative charging and safe last-use cleanup. No unexpected failed profile spans.
- Current telemetry has 2, 417 sequential records, 2, 412 resource observations and 2, 410 live samples. Sample maxima/minima match the receipt; finite observations stay within all caps/reserves. Maximum monotonic sample gap 0.405115s versus 0.343111s baseline; configured 0.25s sleep is not a continuous hard quota.

## Exact invocation reconciliation

| Scope | C3.1a | C3.1a+C3.1u | Change |
| --- | ---: | ---: | ---: |
| Ten comparisons, 116 each |1, 160|1, 160|0|
| Five uniqueness passes |170 (34 each)|90 (18 each)|−80|
| Other SQL |297|297|0|
| **Total** |**1, 627**|**1, 547**|**−80 / −4.917%**|

All ten comparison scopes contain 116 calls and all five uniqueness scopes 18. The 400 full_key_stats spans split into 320 comparator and 80 standalone spans. Standalone grouping remains 80 queries; only separate bucket counts disappear. These are measured logical SQL calls, not physical scans.

## Timing: do not interchange boundaries

| Monotonic scope | Baseline s | Current s | Change s | Change |
| --- | ---: | ---: | ---: | ---: |
| Worker body | 611.697774 | 644.930096 | +33.232322 | +5.433% |
| Supervised receipt, prepublication | 611.841417 | 645.124125 | +33.282707 | +5.440% |
| Supervisor monitor | 611.841386 | 645.124093 | +33.282708 | +5.440% |
| Five uniqueness passes, inclusive | 98.500960 | 54.814689 | -43.686271 | -44.351% |
| Ten exact comparisons, inclusive | 505.850310 | 582.417762 | +76.567452 | +15.136% |
| SQL execution, exclusive | 611.182478 | 644.286251 | +33.103774 | +5.416% |
| Two staged invocations, inclusive | 460.597209 | 467.499206 | +6.901996 | +1.498% |

Inclusive rows overlap; do not add them. Worker body excludes authorization, profile publication and parent finalization. Receipt elapsed is constructed before evidence hashing/publication; monitor timing is not whole CLI timing. Parent monitoring is concurrent, so outer-minus-worker is not isolated supervisor overhead.

User-provided terminal measurements (rounded, not checksum-bound to receipts):

| Terminal scope | Baseline s | Current s | Change s | Change |
| --- | ---: | ---: | ---: | ---: |
| real | 727.58 | 645.27 | -82.31 | -11.313% |
| user | 1213.31 | 1263.25 | +49.94 | +4.116% |
| sys | 31.20 | 49.79 | +18.59 | +59.583% |
| total_CPU | 1244.51 | 1313.04 | +68.53 | +5.507% |

The raw real decrease is not evidence of an algorithmic speedup:the baseline contains a large wall-clock/monotonic discrepancy. Worker time is up 5.433%, supervised time up 5.440%, and aggregate CPU time up 5.507% in these observations. CPU user/sys is not a physical-I/O, scan or supervisor-only measurement.

## Runtime discrepancy: supported localization

Baseline real−supervised is **115.738583s**; current is **0.145875s**. Retained baseline phase UTC values locate **115.600567s** of the difference inside `resume_staged_fragments`:

| Resume phase | Monotonic s | UTC interval s | UTC−monotonic s |
| --- | ---: | ---: | ---: |
| C3.1a |339.310330|454.910897|115.600567|
| C3.1a+C3.1u |351.107878|351.107626|−0.000252|

Consecutive baseline dependency-emission stage journal mtimes span 238.592250s while that stage records 122.991006 monotonic seconds, leaving 115.601244s. Root EXECUTION_PLAN→FINALIZED mtimes span 727.458734s baseline and 645.142478s current, consistent with the supplied terminal real scopes. Removing the phase gap from the baseline real-minus-supervised difference leaves 0.138015s, close to the current 0.145875s boundary residual. This is diagnostic accounting, not a replacement or corrected benchmark.

**Confirmed:** a roughly 115.600s clock-domain discrepancy occurred within the baseline worker resume/dependency-emission phase. It was not ordinary 115s parent startup/finalization overhead. Other phase UTC/monotonic differences are submillisecond-scale, and current phases show no comparable discrepancy. Filesystem timestamps corroborate the wall-clock ordering but are not independent power/clock telemetry.

**Unresolved:** host sleep/suspend with differing clock accounting, wall-clock adjustment or another elapsed-time-source effect. No retained power/clock records identify which. It is not justified to call it proven sleep, proven CPU idle or 115s of unmonitored running work. Both supplied real times are below 900s; however strict elapsed-wall budget behavior across suspend/clock changes remains unverified. Review that policy separately before stress integration; do not change clocks or limits in this review.

## Comparable exclusive categories

Ancestor-first attribution separates standalone uniqueness from comparator statistics even though both use full_key_stats. Every SQL interval is assigned once; other events contribute only exclusive time. Each distribution reconciles to its worker body.

| Category | Calls old→new | Baseline s | Current s | Change s | Change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Comparator side statistics | 320→320 | 197.860251 | 230.085278 | +32.225027 | +16.287% |
| Strict exact values | 80→80 | 204.069106 | 225.638798 | +21.569692 | +10.570% |
| Semantic exact values | 80→80 | 102.704278 | 125.234400 | +22.530122 | +21.937% |
| Standalone bucket counts/groups→stats | 160→80 | 98.478367 | 54.791727 | -43.686640 | -44.362% |
| Other SQL | 287→287 | 5.981559 | 6.162945 | +0.181386 | +3.032% |
| Initial uniqueness | 10→10 | 0.908916 | 0.973314 | +0.064398 | +7.085% |
| Routing views/final counts/cleanup | 360→360 | 0.682363 | 0.816108 | +0.133744 | +19.600% |
| Other exclusive intervals | 2807→2759 | 0.515296 | 0.643845 | +0.128548 | +24.946% |
| Comparator schemas | 320→320 | 0.483542 | 0.567648 | +0.084106 | +17.394% |
| Independent whole counts | 5→5 | 0.008296 | 0.009407 | +0.001111 | +13.391% |
| Standalone schemas | 5→5 | 0.005799 | 0.006627 | +0.000828 | +14.279% |

The target standalone bucket envelope improves 98.478367→54.791727s (−44.362%); all five complete uniqueness spans improve 98.500960→54.814689s (−44.351%). This is a verified localized timing observation. Everything outside those five spans grows 513.196814→590.115407s (+76.918593s). Unchanged comparison scopes account for 76.567452s of that growth, offsetting the 43.686271s localized reduction and producing a 33.232322s worker increase. This reconciles observed times, not their causes.

Comparator statistics rise 16.287%, strict value queries 10.570% and semantic value queries 21.937%, with the same invocation counts and unchanged code/predicates. Host load, cache/planner state, query scheduling and encoding/order differences or interactions with preceding queries are possible confounders; none is isolated. File hashes increase 290→306 calls and 0.273829→0.321407s; all worker non-SQL exclusive time increases only 0.128548s. That observed envelope does not explain the 33s worker increase; concurrent parent CPU/kernel cost is not separately measured.

## Resources and compliance

| Outer sampled metric | Baseline bytes | Current bytes | Change bytes | Change |
| --- | ---: | ---: | ---: | ---: |
| sampled_peaks.rss_bytes | 826, 851, 328 | 712, 949, 760 | -113, 901, 568 | -13.775% |
| sampled_peaks.spill_bytes | 308, 740, 096 | 336, 625, 664 | +27, 885, 568 | +9.032% |
| sampled_peaks.trial_bytes | 314, 262, 092 | 336, 725, 617 | +22, 463, 525 | +7.148% |
| minimum_reserves.available_ram_bytes | 4, 517, 232, 640 | 4, 450, 992, 128 | -66, 240, 512 | -1.466% |
| minimum_reserves.free_disk_bytes | 236, 401, 192, 960 | 234, 346, 401, 792 | -2, 054, 791, 168 | -0.869% |

Both full outer scopes cover the historical comparison and are comparable. Current RSS peak is during resume, not the historical-equivalence phase as in C3.1a. Spill/storage peak in the initial checkpoint probe. Component-only comparisons are also recorded in JSON; component monitors exclude the separate historical comparison, so do not mix them with outer peaks.

Current outer observations remain below 2 GiB RSS, 8 GiB spill and 24 GiB storage, and above 2 GiB RAM / 32 GiB disk reserves. Parent and component samplers observe slightly different extrema; these are sampled maxima/minima, not continuous hard OS quotas. Monotonic completion is 645.124125s and supplied real 645.27s, below 900s. No resource/monitoring/finalization failure is recorded. Limits are unchanged.

## Decisions

- **Analytical equivalence: PASS.** Exact bounded data, all five uniqueness roles, independent references, 29 integrity checks, recovery and manifest evidence are accepted.
- **Operational compliance: PASS for this run’s retained protocol and observations.** Current clock boundaries agree closely, supervision completes and finalizes successfully. The earlier baseline discrepancy leaves suspend/clock-change wall-budget semantics unresolved; this is not a change to the result or limits.
- **Computational efficiency: mixed.** Eighty fewer calls and about 44% lower uniqueness-stage elapsed cost are observed, but net worker and CPU time increased. The smaller raw real figure is confounded by the baseline clock gap. No causal whole-run performance claim is supported.

**Retain C3.1u provisionally:** its bounded semantics and query reduction are verified, and the target operation is locally faster in this observation. Do not label it an end-to-end speed improvement or revert it based on one confounded pair. No rollback or new run is authorized by this review.

Before largest-group stress integration, review timebase/suspend-budget semantics and the unchanged comparison variance; freeze this validated revision and define the staged adapter, source integrity, complete dependency closure and one shared budget. The current bounded run does not establish fit for 16, 872, 125 rows / 6, 748, 180 pairs plus source selection/hashing.

Further optimization is not automatic. Comparator stats plus exact values now consume roughly 90% of worker time; C2/C5 remain hypotheses without isolated routing/JSON costs. C4’s four local uniqueness spans have shrunk to 25.974601s (~4% of worker); the independent global pass 28.840088s remains mandatory. Do not add a cache, proof reuse or another fusion solely because logical calls fell. Any future causal performance study or optimization needs separate scope and authorization; none is scheduled here.

Only these two requested review notes were written. Previous receipts, plans, historical evidence, source checksums, code, F01–F59 and resource limits remain unchanged. No repeated historical scan, benchmark, code change, new optimization, BigQuery, stress orGit operation occurred. Stop for review.
