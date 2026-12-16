> Public derivative: operational paths/identifiers omitted; private evidence is unavailable as linked. Historical stage language is retained; the current intermediate checkpoint governs publication status.

# C3.5 query fusion results review

Reviewed 2026-12-10 (Asia/Nicosia).

**ACCEPTED for the bounded workload: worker PASS, finalized supervisor PASS, profiling acceptance PASS.** All 41 retained-evidence checks pass. The recovered baseline remains worker PASS / supervisor FAIL. The [JSON review — private/unavailable evidence](phase2_intermediate_publication.md) records evidence checksums, individual checks and full numerical differences.

Only retained metadata, logs, code checksums and fragment file stats were inspected. No dataset bytes were reopened, SQL or tests run, implementation changed, or historical workload repeated.

## Acceptance

- The sealed plan, execution-plan copy, nine code seals and launch-time preflight binding match. All four input descriptors and 20 physical-part descriptors equal the baseline, including SHA, size, row count and schema. `/tmp` versus `/private/tmp` is the expected macOS path alias.
- `FINALIZED.json` binds both pending receipts by checksum and size. Validation, profile and telemetry hashes match. Worker exit is 0; monitoring completed with an empty terminal tree and no primary, secondary or cleanup errors.
- Exact worker validation records 1,968,235 rows, 786,432 pairs, 2,377 metadata rows, zero duplicate groups and zero original/stored/historical mismatches. Fragment counts are 786,432 / 96 / 785,954 / 393,376. Schema, NULL, JSON, reported_dates and directional checks pass. Temporal results remain 798 comparisons and 4 gap flags. The complete bucket vector equals the baseline.
- Four committed fragments, manifest roles, plan binding, schema and validation flags agree. Current fragment sizes match their descriptors. The worker records all 29 historical hashes passing before and after execution; this review does not rehash dataset files.
- Recovery has exactly the planned first CheckpointProbe failure followed by PASS. The committed pair is unchanged, is not re-emitted, and cumulative charging and last-use cleanup are preserved. There is one successful VALIDATED journal.
- Telemetry contains 2,325 sequential records, including 2,320 resource observations and 2,318 live samples. Recomputed extrema match the receipt and every recorded observation satisfies the limits. The mean sample gap is 0.263828s and maximum 0.343111s; the configured 0.25s sleep is not a continuous hard quota.

## Comparable timing scopes

| Scope | Baseline s | Optimized s | Change s | Change |
| --- | ---: | ---: | ---: | ---: |
| Worker body, inclusive | 823.830482 | 611.697774 | -212.132708 | -25.750% |
| SQL execution, exclusive | 823.291539 | 611.182478 | -212.109062 | -25.764% |
| Ten exact comparisons, inclusive | 717.258847 | 505.850310 | -211.408536 | -29.475% |
| Two staged invocations, inclusive | 617.931315 | 460.597209 | -157.334106 | -25.461% |

Inclusive rows overlap and must not be added. Worker-body timing excludes authorization wait, profile publication and parent finalization.

The optimized supervisor monitor records **611.841386s**. Its receipt records **611.841417s** before evidence hashing and receipt publication. Subtracting worker time leaves **0.143644s**, a non-worker elapsed residual, not isolated supervisor CPU or causal overhead. Parent monitoring runs concurrently.

**NOT VERIFIED:** equivalent baseline supervisor elapsed and both total command runtimes. The baseline parent receipt was lost, and `/usr/bin/time` output is not retained in the supplied artifacts. Absolute and relative total-command or supervisor-overhead differences cannot be recovered. The recorded monitor scope is 288.158583s below 900s and publication checks passed; this is not an exact final CLI duration or a largest-group budget forecast.

## Exclusive runtime distribution

Every SQL interval is assigned once by ancestor scope, linked fetch and comparator branch. Other events contribute only exclusive time. The distributions sum to the worker-body totals without nested double counting.

| Category | Calls old→new | Baseline s | Optimized s | Change s | Change | New worker share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Strict exact value queries | 80→80 | 208.208524 | 204.069106 | -4.139419 | -1.988% | 33.361% |
| Comparator mass and duplicate statistics | 640→320 | 402.091638 | 197.860251 | -204.231387 | -50.792% | 32.346% |
| Semantic exact value queries | 80→80 | 105.724386 | 102.704278 | -3.020108 | -2.857% | 16.790% |
| Standalone uniqueness grouping | 80→80 | 49.941903 | 49.471148 | -0.470755 | -0.943% | 8.088% |
| Standalone counts/schema | 90→90 | 49.524658 | 49.021314 | -0.503344 | -1.016% | 8.014% |
| Other SQL | 287→287 | 5.737533 | 5.981559 | +0.244027 | +4.253% | 0.978% |
| Initial uniqueness grouping | 10→10 | 0.893394 | 0.908916 | +0.015522 | +1.737% | 0.149% |
| Routing views, final counts and cleanup | 360→360 | 0.685770 | 0.682363 | -0.003407 | -0.497% | 0.112% |
| All other exclusive intervals | 3099→2807 | 0.538942 | 0.515296 | -0.023646 | -4.387% | 0.084% |
| Bucket schema queries | 320→320 | 0.483733 | 0.483542 | -0.000191 | -0.039% | 0.079% |

## Logical-call reconciliation

| Scope | Baseline | Optimized | Reduction |
| --- | ---: | ---: | ---: |
| Each complete comparison | 148 | 116 | 32 (21.622%) |
| Ten comparisons | 1,480 | 1,160 | 320 |
| All other SQL | 467 | 467 | 0 |
| **Whole worker SQL** | **1,947** | **1,627** | **320 (16.436%)** |

Each of the ten retained comparison scopes independently contains 116 calls and preserves its row count and bucket vector. The profile records 160 bucket comparisons, 320 fused side-stat calls and five unchanged standalone uniqueness passes.

**The comparator still performs 320 full-key grouping queries.** The baseline also issued 320 separate bucket count queries, costing 200.181501s, alongside grouping queries costing 201.910137s. The optimized 320 group/stat queries cost 197.860251s. Counts are now derived from groups; exact duplicate detection remains. SQL calls containing GROUP BY stay at 418 overall. The old uniqueness-helper label falls from 410 to 90 because 320 operations now carry the fused-stat label, not because grouping disappeared.

The combined statistics envelope decreases **204.231387s / 50.792%**. Comparing old grouping alone with new fused grouping gives a smaller **4.049886s / approximately 2.006%** decrease. Strict and semantic value-query counts remain 80 each. Their times also fall by 4.139419s and 3.020108s despite unchanged SQL. These figures explain the observed difference arithmetically, not as a controlled estimate of causal savings. Logical calls are not physical scans.

## Resources: compare matched scopes

| Component-only sampled metric | Baseline bytes | Optimized bytes | Change bytes | Change |
| --- | ---: | ---: | ---: | ---: |
| Peak RSS | 702,791,680 | 701,726,720 | -1,064,960 | -0.152% |
| Peak spill | 317,915,136 | 308,740,096 | -9,175,040 | -2.886% |
| Peak trial storage | 317,937,024 | 313,775,522 | -4,161,502 | -1.309% |
| Minimum available RAM | 4,935,368,704 | 4,487,364,608 | -448,004,096 | -9.077% |
| Minimum free disk | 238,118,191,104 | 236,401,192,960 | -1,716,998,144 | -0.721% |

Component monitoring excludes the separate historical comparison. The new **outer** monitor covers it and records:

| Outer observation | Bytes | Limit/reserve |
| --- | ---: | --- |
| Peak RSS | 826,851,328 | At most 2 GiB |
| Peak spill | 308,740,096 | At most 8 GiB |
| Peak trial storage | 314,262,092 | At most 24 GiB |
| Minimum available RAM | 4,517,232,640 | At least 2 GiB |
| Minimum free disk | 236,401,192,960 | At least 32 GiB |

The outer RSS peak occurs during historical equivalence at 506.195s; spill peaks during the initial probe and storage during resume. Baseline outer telemetry is unavailable, so no valid full-run resource percentage comparison exists. Independent component sampling observed a lower RAM minimum of 4,487,364,608B; it also remains above reserve. Observations are sampled extrema, not absolute continuous maxima. All existing limits are unchanged.

## Interpretation and confounders

Verified improvements are the exact logical-call reduction, accepted bounded results, successful finalized supervision and the observed **212.132708s / 25.750%** worker-body reduction. There is only one observation per revision. Cache state, host load, DuckDB planning and file layout were not controlled. The parent now performs hardened inventory and incremental fsync. Unchanged value queries also became faster. Do not assign the whole difference to C3.1a or infer causal profiling overhead.

Derivative Parquet bytes differ: 22,891,993→23,525,907, an increase of 633,914B / 2.769%. Independent writes need not be byte-identical; exact logical comparisons pass and the old 29 artifacts remain sealed. The cause of encoding/order differences is unresolved and may affect reads. Expanded code/metadata checks add 14 file hashes/verifications; hashing time rises from 0.264662s to 0.273829s.

Remaining exclusive work is dominated by exact value queries (306.773384s, 50.151%), fused statistics (197.860251s, 32.346%) and standalone count/schema/grouping queries (98.492462s, 16.101%). Routing-hinted SQL bundles 99.102707s and JSON-hinted SQL 202.398898s, with overlap and hidden work behind views. Hash-only, JSON-only, decode and physical scan costs remain unknown.

## Remaining optimization choices

- **C3.1u:** the clearest lower-risk follow-up if more runtime reduction is needed. Five standalone uniqueness spans still cost 98.500960s. Fusing their counts with grouping could remove 80 logical calls while retaining every pass. Savings remain unverified; require synthetic differentials, unchanged bucket/global mass checks and a separately authorized bounded review.
- **C4:** narrow immutable fragment-local proof reuse remains worth designing. Four local standalone uniqueness spans cost 49.216099s; the independent global pass costs 49.284861s and must remain. Bind any reusable proof to file SHA, size, schema, input/code/plan, comparator policy and bucket vector. Mutation, replacement, recovery and manifest changes must invalidate it. Never replace independent source comparison or global assembly checks with local proof. The measured envelope is not a promised saving.
- **C2:** still a conditional candidate because fused statistics and value queries repeatedly consume routed views. A sealed routing cache might avoid repeated serialization/filtering, but its operator cost is not isolated. Cache construction and storage can recreate the spill problem. Require exact cache/source equivalence, full-key equality under collisions/NULLs/skew, complete mass, invalidation and recovery. No monolithic union CTAS or hash identity.
- **C5 and C3.1b/c/d:** possible higher-risk work on JSON projections, paired grouping or a different exact multiset algorithm. No pure JSON or operator saving is measured. Preserve numeric/NULL/JSON behavior, duplicate detection, mismatch counts and the frozen legacy oracle; evaluate memory/spill before adopting.
- **C6/C7/C8:** digest, codec and bounded intermediate-build tuning are not first runtime priorities: file hashing is 0.273829s, four COPY calls 0.454074s and builds under 2s. Decode, producer projection and larger-scale dependency state remain unresolved. Do not trade integrity or temporal/directional closure for a small unverified gain.

**Largest-group readiness remains NOT ESTABLISHED.** The bounded result does not prove runtime, skew or spill fit for 16,872,125 rows / 6,748,180 pairs, especially with source selection and two source hashes. A staged-v2 stress adapter, source-integrity and closure contracts, strict fragment handling and one shared budget remain separate integration work. C3.1u/C4/C2 are conditional options, not proven prerequisites or solutions for largest-group fit. No stress or optimization is authorized by this review.

Only the requested Markdown and JSON review files were created. Historical receipts, manifests, source checksums, code, F01–F59 and resource limits remain unchanged. No historical rerun, dataset scan, code change, additional optimization, BigQuery, stress or Git operation occurred. Stop for review.
