> Public derivative: operational paths/identifiers omitted; private evidence is unavailable as linked. Historical stage language is retained; the current intermediate checkpoint governs publication status.

# Remaining optimization assessment

Phase 2.7 · Step 2B · 10 December 2026

**Assessment complete; proposed research order for review: C2 → C4 → C5 → C8 → C7 → C6.** This is an investigation priority, not measured speedup ranking or permission to implement. All six candidates remain open. C7 also has a separate potential resource-feasibility role that this bounded-runtime order does not dismiss.

[Structured assessment — private/unavailable evidence](phase2_intermediate_publication.md) · [Current journal](research_methodology_and_lessons_learned.md) · [C3.1u.5 accepted results](phase2_c3_1u_5_results_review.md) · [C3.5 accepted baseline](phase2_c3_5_query_fusion_results_review.md)

## Evidence and measurement boundaries

**Measured/recorded:** the accepted bounded workload remains 1,968,235 rows / 786,432 pairs, exact mismatch/duplicate checks PASS, 798 temporal comparisons / 4 gap flags and 29 pre/post historical seals as recorded. C3.1u remains provisionally retained. No data or raw profiling events were rescanned for this assessment.

| Latest C3.1a+C3.1u exclusive category | Calls | Seconds |
| --- | ---: | ---: |
| comparator_side_statistics | 320 | 230.085278 |
| strict_value | 80 | 225.638798 |
| semantic_value | 80 | 125.234400 |
| standalone_bucket_statistics | 80 | 54.791727 |

The first three disjoint categories total **580.958476 seconds / 90.081% of the 644.930096-second worker**. This is derived accounting, not isolated routing, JSON, decoding or I/O cost. Five uniqueness spans total 54.814689 seconds inclusive, of which four local spans 25.974601 and the independent global pass 28.840088; do not add these inclusive spans to their child SQL categories.

C3.1u reduced calls 1627→1547 = 1160 comparison + 90 standalone uniqueness + 297 other. Uniqueness spans fell 98.500960→54.814689 seconds, but worker rose 611.697774→644.930096 (+5.433%); unchanged comparisons rose 505.850310→582.417762 seconds. The record supports a local gain and mixed net efficiency, not causal regression or end-to-end speedup.

**Timing caveat:** the approximately 115.600-second wall/monotonic discrepancy in the accepted C3.1a baseline remains localized to resume/dependency emission and unresolved. Do not interpret terminal real 727.58→645.27 seconds as algorithmic gain, manufacture a corrected baseline or infer suspend-safe wall-budget behavior. Use matching monotonic scopes with the clock-policy caveat; cache/host/planner/encoding variation and single observations remain confounders.

**Theory/proposals:** reuse can amortize repeated computations only if construction, verification, retained work and invalidation cost less than the avoided work. No remaining candidate has verified savings. Historical C3.1a feature hints are labelled below; they overlap and do not provide current physical-scan/operator counts. Amdahl bounds apply only conditionally to fixed comparable work; candidate envelopes are neither removable time nor additive forecasts.

## Ranking by evidence, opportunity and risk

| Rank | Candidate | Evidence strength | Possible benefit / research risk |
| --- | --- | --- | --- |
| 1 | C2 routing once | Repetition documented; pure cost unmeasured | Broadest reach across dominant consumers; extra materialization and binding make risk high. Design/accounting first. |
| 2 | C4 proof reuse | Best-localized current envelope; reuse scope still needs proof | Smaller 25.975 s local envelope; high independence/invalidation risk. Narrow alternative if C2 is not credible. |
| 3 | C5 JSON projections | Costly semantic consumers; pure JSON unmeasured | Conditional parse/extraction reuse; type/missingness and wide-state risk high. |
| 4 | C8 projection/layout | Lazy consumer reuse plausible; write cost small | Memoization/read opportunities distinct from codec tuning; CTAS/byte-seal risk. |
| 5 | C7 typed state | Small bounded build cost; larger-state need unverified | Limited observed CPU upside, potential stress-memory role; closure/recovery complexity very high. |
| 6 | C6 descriptors | Direct measured work is subsecond | Small bounded opportunity; trust-boundary mistakes costly. Revisit if cache/check traffic grows. |

Proposed research priority, not a measured speedup ordering: C2 broad consumer reach with unisolated mechanism; C4 best-defined but smaller local envelope and proof risk; C5 semantic consumer opportunity; C8 conditional producer/read work; C7 low bounded CPU but separate potential resource role; C6 small measured bounded metadata work. Evidence strength, possible benefit and correctness/resource risk are intentionally separate.

## Candidate assessments

### C2 — Compute routing once

**Current evidence:** Current C3.1a+C3.1u exclusive comparator side statistics 230.085278 s, strict values 225.638798 s and semantic values 125.234400 s total 580.958476 s (90.081% of worker), derived from disjoint accepted categories. These are consumer envelopes, not routing-only time. Earlier accepted C3.1a has 480 routing-hinted logical calls / 99.102707 s bundled; this is historical textual-feature evidence, not the current C3.1u routing count/cost or a physical-scan measure.

**Mechanism (proposed):** Build a versioned auxiliary route once for each immutable validation input/relation, keyed by the complete twelve typed output-key columns and the existing deterministic policy. Reuse bounded bucket-addressable inputs across checks while preserving original payload, multiplicity and independent source relations. No monolithic all-output CTAS; no helper route overwrites the logical payload column named bucket.

**Potential benefit (NOT VERIFIED):** Potentially amortize repeated key serialization/hash/filter work and permit bucket pruning across several consumers. Pure routing cost, optimizer reuse and net savings are unmeasured; the 580.958476 s and historical 99.102707 s envelopes are not removable-time estimates. Construction, verification, reading and invalidation can outweigh reuse.

**Memory/spill:** Extra typed rows/routes/files, bucket indexes and writes consume RSS, spill and trial storage; coexisting source/cache/output can recreate the CTAS peak. A lazy view may not compute once; an actual cache needs bounded lifetime and guarded accounting. No additional cache budget or parallelism is assumed.

**Analytical equivalence risk:** Rows lost/duplicated or stale routes; differing serialization/collation/type/NULL policy; route tied to payload/order; helper-field leakage; skew. Hashes route only and never identify exact keys.

**Validation independence risk:** Cache-to-source validation must be independent of the cache producer and preserve duplicate multiplicity. Source/value equality and independent whole counts cannot be inferred from correct routing or reused output alone.

**Complexity:** HIGH: immutable identity/lifetime, bucket representation, invalidation, recovery and profiling attribution; existing dependencies only.

**Required synthetic validation (not run):** Actual equal-key route congruence across shards/order/payload changes and all twelve NULL coordinates; forced collisions and typed extreme keys. Missing/extra/duplicate rows, NULL/out-of-range route, all-empty and single-bucket skew; exact cache/source multiset and independent total reconciliation. Mutation/replacement, code/policy/schema changes, partial commit, restart, stale cache and early cleanup rejection.

**Required historical validation (not run):** After independent design/synthetic approval, one fresh guarded bounded equivalence/recovery plan on the accepted 1,968,235-row / 786,432-pair inputs. Separately time cache creation, source validation, reuse and cleanup; retain every original/stored/historical/global check and all 29 pre/post seals. Net worker/outer cost, not warm-only reuse, decides usefulness.

**Dependencies:** Existing full-key router/equality policy and typed schema; strict manifests and immutable source/code/plan bindings. First specify reuse count and lifetime per relation; keep routing separate from C5 JSON and C8 producer memoization to attribute effects.

**Stress implication:** Best first mechanism-design inquiry for broad runtime opportunity, not implementation authorization or proof of 900 s fit. Needs resource accounting before stress adapter integration; largest-group skew/pruning effectiveness unverified.

**Revisit/promotion rule:** Demote if one-time creation/independent checking dominates or no pruning/reuse is realized; promote only with exactness and net resource/timing evidence. Keep C2 available if more direct operator evidence later identifies routing cost.

### C4 — Reuse validation proofs

**Current evidence:** Current four local uniqueness spans total 25.974601 s versus 49.216099 s in accepted C3.1a; current independent global pass 28.840088 s. Five total spans 54.814689 s. These inclusive scopes are not additional to their SQL children. Earlier C3.1a-based 49.216099 s local opportunity has shrunk after C3.1u; do not rank using the older envelope or count global work as removable.

**Mechanism (proposed):** Let a named fragment-local uniqueness role consume an already established exact same-scope certificate from a comparator on the same sealed stored fragment. Initially invocation-local only. Retain all five explicit proof roles, independently required whole counts and bucket reconciliation, stored round trips, independent source/value comparisons, and fresh physically executed global validation. No compositional global-proof substitution.

**Potential benefit (NOT VERIFIED):** Potentially avoid recomputing an identical local property. At most the targeted portion of the observed 25.974601 s local envelope is relevant before proof binding, retained counts and other costs. Roughly 4% of current worker time is an opportunity envelope; Amdahl reasoning does not make it an achievable saving.

**Memory/spill:** Small certificate state versus C2 full-data caches, but fresh hashes/descriptors and policy checks cost time/I/O. Do not retain heavyweight query state merely to reuse a proof. Proof records/checkpoints count toward total storage.

**Analytical equivalence risk:** Certificate for the wrong relation, comparator branch, schema, keys, row set or bucket policy; duplicate/metadata overlap; changed file after verification. Bind file SHA/size/schema, row count/vector, exact key policy, input/code/plan and validation role.

**Validation independence risk:** HIGHEST conceptual risk: local proof is not global assembly proof; roundtrip is not independent source correctness; cache self-comparison is invalid. No trust transfer across recovery without fresh integrity validation. Existing global/source proofs remain independently performed.

**Complexity:** MEDIUM–HIGH: less data machinery, but explicit proof dependency/invalidation semantics and failure reporting require careful review.

**Required synthetic validation (not run):** Every byte/schema/key/code/input/plan/policy/bucket-vector change invalidates proof; same-path replacement, symlink/mutation and missing/partial certificate fail closed. Negative duplicate cases, metadata overlap, missing/extra/duplicate roles, wrong relation/branch and empty/NULL/skew cases must still fail exactly as reference. Recover with fresh checks; missing private evidence or certificate must not become a pass, zero or inferred proof.

**Required historical validation (not run):** Only after the proof-substitution theorem is accepted: guarded bounded comparison against original and accepted historical output, all roles/recovery/29 seals. Explicitly record executed versus linked checks and their source certificate IDs; compare complete overhead plus local work avoided. No extra full legacy historical rerun solely to reproduce the accepted baseline.

**Dependencies:** Precise same-scope proof matrix; establish which existing comparator result contains complete eligible uniqueness evidence. Preserve C3.1a/C3.1u helpers as regression references; no dependency on C2 implementation.

**Stress implication:** Narrow alternative/second design candidate if C2 accounting is unconvincing. Current smaller envelope cannot justify removing safeguards to reach stress; standalone/global validation remains unchanged until separately approved implementation.

**Revisit/promotion rule:** Promote only if a specific repeated property is demonstrably identical and inexpensive to bind; defer if fresh certificate verification costs exceed avoided work. Do not exclude eventual safe proof reuse because current bounded time is small.

### C5 — Cache JSON projections

**Current evidence:** Current semantic value queries: 80 calls / 125.234400 s exclusive; strict value queries: 80 / 225.638798 s. Strict-string comparison is not all JSON parsing work and remains unchanged. Earlier C3.1a JSON-hinted SQL: 575 calls / 202.398898 s bundled and overlapping other feature sets. No current pure parse/serialize/extraction cost is recorded.

**Mechanism (proposed):** For a bounded bucket and immutable relation, reuse exact extracted key-set/type/value representations while preserving original metrics_json. Scope producer and consumer sides independently; retain exact missing-field/NULL/type policy and the strict historical-string comparison. Do not treat successful parsing as semantic equivalence.

**Potential benefit (NOT VERIFIED):** Could reduce repeated parsing/extraction across semantic checks if evaluation is repeated and not already optimized. The 125.234400 s consumer or 202.398898 s historical hint total is not an achievable saving. Overlap with C2 routing/read work and C8 producer projections must be measured, not added.

**Memory/spill:** Parsed fields/key sets can be much wider than JSON strings; extra bucket state may spill. Limit lifetime to required consumers; count creation, storage, invalidation and cleanup. No monolithic parsed union or increased memory allowance.

**Analytical equivalence risk:** Coercion of integer/float/string/Boolean, NULL versus missing, signed/large integers, nested structures and escaped strings; altered malformed-input failure behavior; JSON reserialization hiding strict mismatches.

**Validation independence risk:** Expected and actual projections must not share the same erroneous producer as their only oracle. Independent source semantics and original JSON bytes remain available; valid cached fields do not certify omitted fields or whole schema.

**Complexity:** HIGH: type-preserving projections, missingness/key sets, cache invalidation and semantic branch isolation; existing DuckDB capabilities only.

**Required synthetic validation (not run):** Missing/extra keys, SQL NULL versus JSON null, Booleans versus numeric/string encodings, signed integer extremes, finite numeric edge cases and nested/escaped values. Strict JSON-string mismatch versus semantic equality; malformed inputs must preserve reference acceptance/failure behavior. Cross-shard duplicates, forced routing collisions, empty/skew buckets, stale/cache corruption, interrupted commit and recovery.

**Required historical validation (not run):** After design/synthetic gates, guarded bounded independent exact and strict comparisons, stored roundtrips, schema/keys/NULLs/reported_dates/directional/temporal 798/4 and all 29 seals. Separate cache build/extraction/reuse from unchanged value-join work; preserve failure outcomes and count accounting.

**Dependencies:** Document branch-specific parse/extraction policy and reuse sites; do not silently broaden accepted JSON domain. A C2 routing representation may assist placement but is not a prerequisite or JSON proof; assess C5 independently first.

**Stress implication:** Potential runtime opportunity in remaining semantic consumers, with substantial correctness/wide-state risk. Does not solve source selection or stress adapter safety; no parse-only speedup or fit is verified.

**Revisit/promotion rule:** Promote if retained/operator evidence later isolates repeated JSON cost; defer if parse work is already shared or wide state costs dominate. Keep candidate open rather than reject on absent isolated timing.

### C8 — Projection and Parquet layout

**Current evidence:** Earlier accepted C3.1a four COPY calls total 0.454074 s, bundled with projection/encoding/compression/writing. Current C3.1u summary does not isolate a new COPY/decode total. Exact logical equality passes although derivative bytes differ between revisions. Current strict/semantic/statistics queries are costly consumers, but their producer reevaluation/read/decode fractions are unmeasured.

**Mechanism (proposed):** Separate (a) memoizing one bounded row-type/bucket producer projection from (b) changing existing lossless Parquet row-group/layout/codec settings. Keep the original payload/types/JSON and independent original-selection reference; layout edits require new output seals, never restamped historical files.

**Potential benefit (NOT VERIFIED):** Memoization might reduce repeated projection/serialization; layout might improve bucket pruning/read/decode. Pure bounded write/codec tuning has a small observed COPY envelope, and output byte-size changes do not identify decode speed. No compression ratio or runtime forecast is justified.

**Memory/spill:** Projection cache adds rows/materialization/spill and can recreate failed output CTAS coexistence. Layout may trade compression CPU, page buffers, row-group overhead and repeated decode differently. Bound row-type/bucket lifetimes; all new files/partials count within 24 GiB and aggregate spill within 8 GiB.

**Analytical equivalence risk:** Cast/type/NULL/date/order-sensitive JSON changes, duplicate loss, different strict payload bytes, schema drift and invalid cache/manifest roles. File byte changes are permitted only for new independently validated artifacts, not historical ones.

**Validation independence risk:** A stored output cannot become its only source reference. Producer→stored roundtrip and original-selection equivalence remain distinct; layout is not a proof of semantic equivalence or source completeness.

**Complexity:** HIGH for memoization; MEDIUM for lossless layout settings, but requires fresh artifact/recovery bindings and exact behavior review.

**Required synthetic validation (not run):** Wide/long JSON and typed/NULL/date values, duplicates, forced collisions, empty/large/skew buckets and raw/normalized cases. Cache/source exact multiset plus stored roundtrip; missing/extra role, changed schema/footer, interrupted write/commit and stale recovered layout. Retain strict historical string equality and original semantic/type comparisons; do not test only compression ratios.

**Required historical validation (not run):** Only after design/synthetic approval, guarded bounded exact comparisons/recovery/29 seals. Decompose producer creation, write, verification and read consumers where existing instrumentation supports it; no format benchmark rerun solely to repeat old ratios. Compare end-to-end cold construction plus reuse, not file size or warm reads alone.

**Dependencies:** Identify whether bottleneck is producer expression, read/decode or encoding before choosing subcandidate; C2/C5 may touch the same projection work. Preserve independent original relation, strict manifests, versioned schema/layout descriptors and unchanged safety policy.

**Stress implication:** Conditional middle-priority runtime/representation research; not a shortcut around CTAS failure or validation. Resource-lifetime design must precede any largest-group use, and current bounded COPY timing cannot exclude read-side opportunities.

**Revisit/promotion rule:** Promote only with identified repeated producer/read work; defer pure codec tuning if write costs remain subsecond. Keep lossless layout and memoization separately open rather than reject the entire candidate.

### C7 — Reuse typed recovery/dependency state

**Current evidence:** Accepted C3.1a intermediate build spans are under 2 s inclusive; recovered original build total 1.697078 s. Latest C3.1u summary does not isolate a new build total. Current committed-pair recovery reuse already works. Historical largest-group output CTAS failed before uniqueness; staged fragments remediate monolithic output lifetime at bounded scale. This does not show typed-state reuse or deeper partitioning is necessary/feasible at largest scale.

**Mechanism (proposed):** Consider separately (a) verified durable typed intermediate reuse across recovery and (b) dependency-preserving staged state partitions for larger working sets. Each state must preserve complete contexts/representations/relations/directions/determinant counterpart sets, opposite-direction degree joins and every observed month needed by previous-observed temporal histories.

**Potential benefit (NOT VERIFIED):** Avoid some repeated transient builds after interruption; bounded opportunity is small. A dependency-complete partition could reduce peak state at larger scale but has no verified runtime/spill benefit. Existing pair-fragment reuse must not be counted again as a new saving.

**Memory/spill:** Durable typed tables/checkpoints add writes, integrity/reload time and coexistence; partition boundary state may be large or skewed. Complete closure can defeat physical shard-sized bounds. No new resource limits or per-stage budget resets.

**Analytical equivalence risk:** Physical/monthly cuts splitting determinant histories or reverse degrees; sum of local distincts/affected-event unions; inferred date unions; raw/normalized identity changes; missing/gap history; stale dependency state or unsafe last-use cleanup.

**Validation independence risk:** Reused typed state must be verified against independent sealed inputs, not merely its own digest or previously derived output. Global/source/roundtrip checks remain; recovery evidence must distinguish reused versus recomputed state.

**Complexity:** VERY HIGH: dependency graph, typed state schema, multi-stage commit/recovery and reverse-direction joins; treat reuse and repartitioning as separate subdesigns.

**Required synthetic validation (not run):** Complete directional dependencies split across physical shards, all-month histories, gaps/additions/removals/first-observation NULLs, normalization collisions and nonadditive date/distinct counts. Interrupted state commits, stale parent/input/code seals, duplicate/missing partitions, idempotent restart and cumulative budget exhaustion. Safe last-use cleanup and exact equivalence to original reconstruction with all schema/type/JSON/reported_dates obligations.

**Required historical validation (not run):** After a separate closure/recovery proof: guarded accepted bounded workload including original/historical comparisons, all 29 pre/post seals, full reconciliation and unchanged 798/4. Measure state persistence/reload/reverification as well as rebuild; bounded PASS alone does not certify largest-group closure or memory benefit.

**Dependencies:** Use current dependency graph and strict fragment plan; largest-group-specific closure/temporal contract cannot copy bounded 798/4. Typed recovery reuse and dependency repartitioning require distinct correctness/acceptance statements; neither depends on accepting C2/C4/C5.

**Stress implication:** Retain as a separate resource-feasibility branch before any stress design depends on it. It may become more important for largest-group memory even though it ranks low for measured bounded runtime. No additional stress attempt authorized.

**Revisit/promotion rule:** Promote if a separately reviewed largest-group state-lifetime accounting identifies a specific remaining oversized intermediate; otherwise avoid durable state complexity to save subsecond builds.

### C6 — Coalesce descriptor checks

**Current evidence:** Current accepted review reports 306 file hashes / 0.321407 s, versus C3.1a 290 / 0.273829 s. This includes required code/input/evidence bindings, not only duplicate artifact hashes. Earlier accepted C3.1a descriptor.verify: 196 calls / 0.195302 s inclusive; parquet.descriptor: 85 / 0.157025 s inclusive. Hash/descriptor totals overlap; do not sum them as savings or label them current C3.1u descriptor timings.

**Mechanism (proposed):** At one proven immutable trust boundary, obtain a verified digest/size/schema/footer descriptor once and pass it to consumers that currently duplicate the same work. Preserve independent fresh verification at recovery, final acceptance and pre/post source boundaries; do not replace content checks by mtime/stat.

**Potential benefit (NOT VERIFIED):** Potentially small bounded reduction in duplicate digest/footer work. No evidence that this resolves the dominant comparison envelope; expensive full-source integrity hashes at different stress boundaries are outside the measured duplicate-descriptor opportunity and remain mandatory.

**Memory/spill:** Small metadata cache; an open-file/snapshot binding may need careful descriptor lifetime. No unbounded digest table or retained data pages. Reduced verification is not a resource optimization if it weakens trust.

**Analytical equivalence risk:** TOCTOU, same-path replacement, changed contents with unchanged size/mtime, stale footer/schema, symlinks or interrupted publication. File identity/open-handle semantics must be explicit, not inferred from a pathname.

**Validation independence risk:** Sharing only identical-scope descriptor work must not erase a later trust boundary or allow a producer to certify its own output semantics. Hash equality remains byte integrity, not logical equality.

**Complexity:** MEDIUM: compact change but subtle filesystem/ownership/invalidation behavior; priority should reflect subsecond measured envelope.

**Required synthetic validation (not run):** Mutation/replacement with same size/mtime, symlink swap, corruption, short read, failed fsync/commit and stale schema/footer. Recovery/final checks still execute freshly; missing/invalid descriptor fails closed; independent semantic comparisons unchanged.

**Required historical validation (not run):** If later justified, one guarded bounded verification/recovery plan records descriptor/digest invocations and cumulative cost while keeping all original/global/historical checks and 29 seals. No separate source rehash benchmark or relaxation of source pre/post checks.

**Dependencies:** C4/C2/C5 may add certificate/cache descriptors; coordinate trust-boundary ownership without bundling candidates into one unassessable change. Need immutable/open-snapshot identity policy before sharing results.

**Stress implication:** Low current runtime priority, possible hygiene/enabler for other caches. Cannot be treated as a prerequisite or solution for largest-group fit; full-source hash cost remains unmeasured in this bounded scope.

**Revisit/promotion rule:** Revisit if descriptor counts/bytes become material after another approved design or at larger scale. Not excluded; preserve as a bounded-scope option with explicit evidence threshold.

## Shared acceptance and non-additivity

- **exactness:** All twelve typed keys, full multiplicity/NULL/empty semantics, strict historical JSON strings and original semantic JSON fields/types/values; schema/reported_dates/directional/temporal closure unchanged.
- **independence:** Independent original selection, stored roundtrip, historical regression reference, all five local/global uniqueness proof roles, independent whole counts and bucket mass; no output-as-reference or hash identity.
- **recovery:** Immutable code/input/plan/schema/policy seals, strict named-role manifests, reject incomplete/extra/duplicate state, fresh recovery verification, safe last-use cleanup and cumulative budget.
- **operational:** Hardened owned-process supervision, incremental telemetry, failure/error preservation and checksum-bound protected FINALIZED; incomplete monitoring cannot PASS.
- **historical:** Existing sealed 1,968,235 rows / 786,432 pairs, zero mismatch/duplicate requirement, 798 temporal comparisons / 4 gaps and 29 pre/post historical seals for this bounded scope only.
- **performance:** Count setup/build/verify/reuse/invalidation/cleanup/publication costs and distinguish worker/monitor/CLI boundaries. Logical invocations are not scans. Report executed versus reused proof provenance and candidate-specific call deltas; baseline 1547 is not a forced target after a different design.
- **limits:** DuckDB 512 MB/two threads, 2 GiB RSS, 8 GiB spill inside 24 GiB storage, 900 s shared budget, 0.25 s monitoring; launch 4 GiB RAM/56 GiB disk, running 2 GiB RAM/32 GiB disk. Caches/partials/journals/proof records all count. No resource increase, parallel work or safety removal.
- **status:** PASS/FAIL/BLOCKED/NOT VERIFIED are scope-specific; disclose unknown operator costs/clock causality. No implementation or performance validation occurs here.

C2 route reuse, C5 JSON reuse and C8 producer memoization may target the same expressions/reads. C4 overlaps work already reduced by C3.1u. C6 verification contributes to every cache/proof cost and cannot erase fresh trust boundaries. C7/C8 can trade runtime for more state/spill. Keep one mechanism per evaluated revision; do not combine their opportunity envelopes or count existing pair reuse/staged cleanup as new savings.

The latest bounded outer observations—RSS 712,949,760 B, spill 336,625,664 B, trial 336,725,617 B—passed their recorded limits. They do not reserve spare capacity for new caches or establish the largest group fits. Preserve pre/post source integrity; no C6 optimization removes those separate boundaries. No new connections, unreviewed parallel execution or memory/spill/runtime increases are proposed.

## Recommended research sequence — no execution scheduled

1. **Measurement/acceptance contract before implementation or launch:** Retain accepted C3.1a+C3.1u revision and 1547 baseline roles; specify matching monotonic worker/monitor and CLI boundaries, unknown cache/host controls, full cache lifetime cost and clock/suspend policy. Non-executing designs can proceed while the 115.600 s cause remains open; stress readiness cannot claim a resolved elapsed-wall guarantee. Gate: A reviewed plan defines operational clocks and unchanged budget; it must not fabricate a corrected baseline or require new workloads as part of this assessment.
2. **C2 mechanism and closure design first:** Specify per-relation route/cache identity, exact multiset oracle, one-time construction/reuse sites, worst-case storage lifetime and invalidation; decide whether meaningful reuse/pruning is possible without monolithic output state. Gate: Proceed to separately authorized implementation only if net work/resource accounting is credible. No unmeasured speed target or predicted call count is accepted as evidence.
3. **C4 narrow alternative/second design:** Map a specific already-proved stored-fragment uniqueness property to an invocation-local certificate. Keep all proof roles, independent counts/reconciliation and fresh global/source/recovery checks. If C2 accounting is weak, C4 may be the first implementation proposal, not an automatic drop-in substitution. Gate: Proof-substitution scope and invalidation accepted before any execution check is replaced; smaller 25.974601 s envelope explicitly acknowledged.
4. **C5 and C8 producer/read-side alternatives:** Evaluate JSON-cache and producer/layout subdesigns against remaining semantic/strict consumers, one mechanism at a time. Use existing evidence to choose a testable hypothesis; do not combine C2+C5+C8 envelopes or presume an optimizer scan count. Gate: Synthetic exactness/negative cases and guarded materialization-lifetime design precede any bounded historical request.
5. **C7 parallel conceptual resource branch; C6 conditional hygiene:** Review dependency-complete typed-state partitioning if stress state accounting identifies an unbounded consumer; keep C7 separate from bounded runtime ranking. Revisit C6 if later cache/certificate descriptors make verification material, preserving fresh trust boundaries. Gate: No candidate excluded; promotion needs new separately accepted evidence or a demonstrable proof/lifetime obligation, not a generic promise of scalability.
6. **One candidate at a time through guarded validation, then adapter review:** For a separately authorized implementation: focused synthetic differential/failure tests, then at most the necessary single sealed bounded historical plan with independent original/stored/historical/global/recovery/29-seal checks. Reuse accepted baseline evidence rather than schedule a redundant full legacy run. A separate controlled performance study would need its own authorization if causal attribution is required. Gate: Accept analytical, computational and operational conclusions separately. If combined checks cannot fit unchanged limits, stop and redesign the plan; no budget reset or omitted assertion. Only after accepted evidence review consider staged stress adapter and a new largest-group plan.

Any later bounded plan must preserve existing exactness/recovery evidence and all 29 historical pre/post checks, use a unique root and fresh code/input seals and hardened-supervisor preflight, and keep construction/validation/recovery/finalization inside one unchanged budget. If the necessary workload does not fit, stop rather than omit checks. Performance repeatability/causal attribution would require a separately scoped study; this assessment schedules no benchmark rerun or redundant baseline execution.

**First justified next request:** C2 mechanism/equivalence/resource-lifetime design using existing code/evidence, with an explicit C4 alternative if routing materialization cannot justify its cost. This is a recommended design scope for review, not implementation authorization. C7 feasibility accounting stays visible before any largest-group integration relies on typed-state partitions.

## Status, preservation and sources

- **PASS recorded:** accepted bounded analytical equivalence, recovery and latest finalized operational protocol.
- **Assessment complete:** six candidates re-ranked and documented; proposed sequence awaits review.
- **NOT VERIFIED:** every candidate benefit, pure routing/JSON/decode cost, physical scans, causal runtime effects, clock cause/suspend guarantee and largest-group fit.
- **BLOCKED / NOT VERIFIED:** full exact pipeline. No B/C/D, Step2C, attempt conversion or Flood-It Power BI completion implied.

Current evidence supersedes older ranking inputs only for this reassessment; historical reviews/receipts are preserved, not restamped. No candidate is permanently excluded. This is an engineering research assessment, not F60 or a changed F01–F59 finding.

The journal receives a current-status link, concise six-candidate summary, proposed decision and agenda reference; progress receives an append-only dated checkpoint linking the accepted C3 results and this design assessment. The approved journal maintenance protocol is followed: scope/status/evidence/baselines and unknowns updated together; no proposal is labelled executed.

Sources: [accepted C3.1u.5 JSON — private/unavailable evidence](phase2_intermediate_publication.md), [accepted C3.5 JSON — private/unavailable evidence](phase2_intermediate_publication.md), [recovered profiling — private/unavailable evidence](phase2_intermediate_publication.md), [earlier feasibility review — private/unavailable evidence](phase2_intermediate_publication.md), [staged contract — private/unavailable evidence](phase2_intermediate_publication.md), [C3.1u proof — private/unavailable evidence](phase2_intermediate_publication.md) and [supervisor contract — private/unavailable evidence](phase2_intermediate_publication.md). JSON contains source hashes and separate evidence/risk/validation fields.

**Documentation checks PASS:** six complete candidate records; all 28 existing journal coverage rows preserved; four intended existing journal sections updated plus one new reassessment section. The original 180,554 progress-log bytes are unchanged (append-only). The other 86 pre-existing documentation/evidence-summary files and all 12 cited source-note hashes are unchanged; 231 local reference occurrences resolve. These are document/preservation checks, not candidate validation or a dataset integrity audit.

Only the two assessment files are created; only the journal and progress log are modified. F01–F59, source checksums, prior receipts/plans/artifacts and unrelated documentation are preserved. No code change, tests, historical scans, benchmark rerun, BigQuery, stress execution, Git operation or public-repository modification. Stop for review.
