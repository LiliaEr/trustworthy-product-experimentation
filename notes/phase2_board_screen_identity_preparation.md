# Phase2.7 Step2B — Board & Screen Identifier Diagnostics: preparation

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


**Latest status:** [Sharded bounded trial](#sharded-canonical-format-trial--bounded-result-2026-12-09) PASS:1,968,235 rows,0 mismatches after explicit memory-validation revision and checkpoint recovery. No full conversion;full exact pipeline remains BLOCKED / NOT VERIFIED. Earlier dated sections retain their historical scope.

2026-12-08. Starting branch `phase-2-floodit`, historical checkpoint. **Cost redesign reviewed: original/unified andB/C/D exceed1GiB;A passes cap but is a partial contract. Full execution remains BLOCKED;no real SELECT,result CSV,staging orStep2C.** This is preparation, not empirical identity validation. No new finding is added.

## Cost gate and stop receipt

Mandatory Dry Run via unchanged `src.floodit_bigquery.create_client`/`dry_run`, locationUS, cache disabled, maximum_bytes_billed1GiB:

| Item | Result |
| --- | ---: |
| Estimated bytes |1,142,201,168 |
| Estimated GiB |1.0637577325105667 |
| Cap bytes |1,073,741,824 |
| Excess bytes |68,459,344 |
| Excess GiB |0.0637577325105667 |
| Real SELECT |0 |
| Actual execution bytes processed/billed |not incurred; Dry Run log fields NULL |
| Additional Dry Runs after excess |0 |
| Result CSV |none |

SQL syntax/types were accepted; `dry_run_succeeded` is **not** budget acceptance. The local cap check stopped immediately after receiving the estimate. No semantic SQL change or additional Dry Run followed that result; only trailing whitespace was removed for a clean patch. No SELECT is authorized or feasible at this cap without a reviewed redesign.

Dry Run input SHA256: `574c328e4a6397f863edb1eefd134026765cda842264d5bfe781acef39243733`.

Prepared file SHA256 after whitespace-only cleanup: `6878ff4a66da7b7ce8984990c0a5e5ca6b82df81a3423c9012e5eb32a187f057`. The SQL token stream is identical; source fields, predicates and analytical scope are unchanged. No second Dry Run was submitted. The cost gate remains BLOCKED; any future execution requires a newly reviewed under-cap design/preflight.

```json
{"timestamp_utc": "2026-12-08", "request_id": "REDACTED_EXECUTION_ID", "sql_file": "28_board_screen_identity.sql", "estimated_bytes": 1142201168, "actual_bytes_processed": null, "actual_bytes_billed": null, "job_id": null, "status": "dry_run_succeeded"}
```

The temporary receipt is `PUBLIC_LOCAL_ARTIFACTS/phase27_step2b_dry_run_receipt.json`; no cloud client, ADC, infrastructure, dependency, IAM, billing or cache settings were modified. `execute_query` and `export_results` were not called.

## Evidence and analytical population

Reviewed: [SQL05](../sql/phase2/05_event_inventory.sql)/[CSV05 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [SQL13](../sql/phase2/13_event_parameter_coverage.sql)/[CSV13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [SQL14](../sql/phase2/14_numeric_parameter_quality.sql)/[CSV14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [SQL27](../sql/phase2/27_level_identity.sql)/[CSV27 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [Step2A results](phase2_level_identity_preparation.md); [dictionary](phase2_data_dictionary.md), [taxonomy](phase2_event_taxonomy.md), [funnel methodology](phase2_funnel_methodology.md), existing safety infrastructure. Phase1 not reread.

Screen population is **all34 event labels with observed firebase_screen_id and firebase_screen_class keys in CSV13**, not only complete cases. All source records for those labels are included, whether keys/IDs/dates are valid or missing. Three labels without either observed key are outside this bounded screen population: app_remove2,639, app_clear_data17, notification_foreground1 rows. Their absence in inventory is not proof of impossible instrumentation. The selected total is5,697,343 of5,700,000 recorded events.

Three disjoint event-label families, with no all-family pool:

| Family | Event types | Source events expected from CSV05 | screen ID key rows expected from CSV13 | screen class key rows |
| --- | ---: | ---: | ---: | ---: |
| normal (six unsuffixed core labels) |6 |232,218 |216,568 |216,568 |
| quickplay (six explicit suffix labels) |6 |1,353,499 |1,268,932 |1,268,932 |
| mode_unknown (all remaining selected labels) |22 |4,111,626 |4,084,376 |4,084,376 |
| selected event union, **not an identity pool** |34 |5,697,343 |5,569,876 |5,569,876 |

Normal/Quickplay are declared label families; mode_unknown includes screen_view/user_engagement, acquisition/session labels, generic gameplay/progression/economy and technical events. Neither screen class nor proximity is used to assign their actual gameplay mode. mode_unknown family pooling is explicit heterogeneous context, not a third verified mode. Board diagnostics apply **only** to the six Quickplay labels requested: challenge board keys are excluded even though observed in CSV13.

Equal screen ID/class marginal counts do not prove row-level joint presence. Usable/joint-valid populations, raw IDs, reuse, FD ambiguity and monthly stability remain **NOT VERIFIED empirically** until a separately authorized redesigned execution.

### Event-specific expected baseline (not SQL28 results)

CSV05 unique-ID counts are marginal per event, not additive into family/period audiences. CSV09 previously found no NULL/blank IDs; future coverage.identified_users should reconcile per event under that snapshot condition. Pool distinct users must be calculated as unions, never summed.

| Family | Event | Source events | CSV05 IDs | screen ID key rows | screen class key rows | board key rows (in scope) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| normal | level_complete | 33986 | 3658 | 33500 | 33500 | N/A |
| normal | level_end | 54582 | 4378 | 48166 | 48166 | N/A |
| normal | level_fail | 17353 | 2379 | 10304 | 10304 | N/A |
| normal | level_reset | 8535 | 1806 | 8492 | 8492 | N/A |
| normal | level_retry | 43345 | 3528 | 42452 | 42452 | N/A |
| normal | level_start | 74417 | 4774 | 73654 | 73654 | N/A |
| quickplay | level_complete_quickplay | 191088 | 5676 | 187186 | 187186 | 191088 |
| quickplay | level_end_quickplay | 349729 | 8168 | 314684 | 314684 | 349729 |
| quickplay | level_fail_quickplay | 137035 | 6343 | 102866 | 102866 | 137035 |
| quickplay | level_reset_quickplay | 122278 | 3517 | 121392 | 121392 | 122278 |
| quickplay | level_retry_quickplay | 29939 | 2940 | 29045 | 29045 | 29939 |
| quickplay | level_start_quickplay | 523430 | 10166 | 513759 | 513759 | 523430 |
| mode_unknown | ad_reward | 1912 | 354 | 1901 | 1901 | N/A |
| mode_unknown | app_exception | 5156 | 789 | 4176 | 4176 | N/A |
| mode_unknown | app_update | 2473 | 2312 | 2144 | 2144 | N/A |
| mode_unknown | challenge_a_friend | 524 | 246 | 355 | 355 | N/A |
| mode_unknown | challenge_accepted | 5 | 4 | 4 | 4 | N/A |
| mode_unknown | completed_5_levels | 1867 | 1597 | 1848 | 1848 | N/A |
| mode_unknown | dynamic_link_app_open | 19 | 11 | 18 | 18 | N/A |
| mode_unknown | dynamic_link_first_open | 16 | 16 | 16 | 16 | N/A |
| mode_unknown | error | 1714 | 595 | 1677 | 1677 | N/A |
| mode_unknown | firebase_campaign | 5411 | 2735 | 4711 | 4711 | N/A |
| mode_unknown | first_open | 4322 | 4319 | 581 | 581 | N/A |
| mode_unknown | in_app_purchase | 27 | 27 | 1 | 1 | N/A |
| mode_unknown | level_up | 35666 | 3898 | 35284 | 35284 | N/A |
| mode_unknown | no_more_extra_steps | 2792 | 1193 | 2771 | 2771 | N/A |
| mode_unknown | os_update | 3290 | 3003 | 2249 | 2249 | N/A |
| mode_unknown | post_score | 242051 | 8580 | 230825 | 230825 | N/A |
| mode_unknown | screen_view | 2247623 | 14077 | 2247623 | 2247623 | N/A |
| mode_unknown | select_content | 105139 | 11111 | 101749 | 101749 | N/A |
| mode_unknown | session_start | 74353 | 12261 | 74082 | 74082 | N/A |
| mode_unknown | spend_virtual_currency | 9363 | 2044 | 9291 | 9291 | N/A |
| mode_unknown | use_extra_steps | 8945 | 1884 | 8874 | 8874 | N/A |
| mode_unknown | user_engagement | 1358958 | 13588 | 1354196 | 1354196 | N/A |

All1,353,499 Quickplay source records have board key/STRING slot in prior CSV13. This does not establish nonblank board values, uniqueness or attempt identity. Normal screen IDs mix INT64/DOUBLE; Quickplay uses INT64 in retained coverage; several mode_unknown labels also mix numeric slots. SQL14 did **not** profile firebase_screen_id numeric values. SQL27's DOUBLE-only joint level/name population is a warning about selection, not evidence that the same selection pattern holds for screen ID/class.

## Source-event grain and normalization

- Source bounds are constant `_TABLE_SUFFIX BETWEEN '20180612' AND '20181003'`. One row per selected original event is preserved through extracted/inspected/technical/normalized/parameter_inspection. No deduplication by ID/time/name and no timestamp field or sequence order is used. Correlated parameter arrays preserve missing keys and every duplicate key record. They are never cross-UNNESTed with each other at source grain.
- user_pseudo_id is an exact internal STRING; TRIM only tests blankness. Invalid/missing IDs remain in global event mass and coverage; only user-scoped metrics exclude them. No raw or hashed user identifier, user-specific determinant/value row or individual history reaches output.
- Board and screen class: one key record, one populated STRING slot, nonblank under TRIM. Original case/padding retained. Empty and nonempty whitespace-only strings distinguished; trim/lower effects diagnostic only. Numeric/text coercion is not performed.
- Screen ID: one key record and one numeric slot, no STRING/conflict. INT64 retained exactly across signed INT64 range. FLOAT/DOUBLE must be finite, integral, abs≤2^53−1 and safely castable to INT64. Zero/negative IDs retained technically with diagnostics, not semantic endorsement. No numeric-slot COALESCE. Raw ID is a typed numeric JSON token; normalized ID is exact validated INT64 rendered as STRING.
- Numeric quality keeps all populated raw slots, including duplicates/conflicts. FLOAT64-projected min/max are diagnostics; exact_int_min/max separately preserve INT64 extrema. Unsafe float values are flagged/excluded from identity mappings; already lost floating precision cannot be repaired. Big JSON integers may serialize as strings; import explicitly as integer/opaque text as appropriate.
- Raw/normalized representations use the **same technical-valid subset**. Board/class strings are unchanged in both. Equal board statistics across representations are expected copies; they are not independent populations or empirical proof of normalization.
- Key, non-null, technically valid and joint-valid coverage are separate. Non-null means any populated slot in any record of that key; validity requires exactly one key/slot and allowed type/value. Ratios divide by all source events of the named event/family/period; zero denominator→NULL. Board fields outside Quickplay are NULL/N/A, not missing-board zeros.

## SQL28 CTE structure

The complete proposed [SQL28](../sql/phase2/28_board_screen_identity.sql) is copied below.45 CTEs are organized into these explicit stages:

| Stage / CTEs | Grain and role |
| --- | --- |
| event_catalog; source_events |34 declared labels/families; one original event with reported date, raw parameters and internal ID |
| extracted; inspected; technical; normalized; parameter_inspection |one source row; three independent correlated arrays; counts/types/NULL/conflicts/strings; validated board/ID/class; per-key diagnostics |
| scope_catalog; scoped_events; coverage_catalog; coverage |event or same-family pool; all-period/month; fixed coverage grid with zero-event contexts retained |
| presence_categories; presence_catalog; presence |screen ID/class binary categories, plus board/ID binary and triple presence categories only Quickplay; complete exclusive grids |
| parameter_quality; numeric_slots; numeric_quality |per-key source-event and parameter-record diagnostics; independent raw screen numeric slot branch |
| represented_events; entity_occurrences |deliberate raw/normalized and board/screen copies only after technical extraction; not new independent populations |
| entity_user_counts; entity_reuse |PRIVATE user×value counts, repeats and reported-date/month reuse; public aggregated per-value reuse counters |
| entity_values; entity_diagnostics; entity_summary |events/distinct users per board or ID, event-type presence, dates/months, cross-user values and global/user-scoped cardinality |
| per_user_entity_counts; user_entity_hist |PRIVATE values-per-user then public histogram only; no user key/list output |
| relations; relation_pairs; pair_degrees; relation_summary |joint-valid board↔screen and screen↔class pairs, both global FD degrees and affected-event union |
| dependency_atoms; global_dependencies; user_dependencies; user_dependency_hist |each direction explicit; global determinant rows; PRIVATE user-scoped determinant rows reduced to degree histograms |
| global_sets; global_base; global_differences; global_temporal |exact monthly counterpart set membership and additions/removals relative to previous observed month; no hash signature approximation |
| user_sets; user_base; user_differences; user_temporal; user_temporal_flags; user_temporal_hist |PRIVATE exact user-scoped monthly sets and comparisons, public flag/count histograms only |
| output |13-column aggregate-only UNION; no source rows, private IDs or histories |

Exact set differences avoid potentially huge counterpart arrays and probabilistic hash equality. Duplicate elimination in `global_sets`/`user_sets` defines counterpart sets **after** event mass has been counted; it is not source-event deduplication. NULL-aware joins preserve all-period keys. A repeated start emission means another recorded named start for the same ID/board; it is not a new inferred attempt.

## Output contract

No result CSV is created. All actual row counts/data distributions remain unmeasured. Expected outer schema:

| Column | Type | Meaning |
| --- | --- | --- |
| row_type | STRING |one of13 public aggregate types below |
| family | STRING |normal/quickplay/mode_unknown; never silently combined |
| scope | STRING |event or family |
| event_name | STRING |actual event label or reserved __NORMAL__/__QUICKPLAY__/__MODE_UNKNOWN__ |
| period_kind | STRING |all_period or month |
| reported_month | DATE nullable |first of reported month; NULL for all_period |
| representation | STRING |raw,normalized,not_applicable |
| entity_kind | STRING |board,screen_id,screen_class parameter name, relation name or N/A; row-type-specific |
| direction | STRING nullable |left_to_right/right_to_left; presence category; numeric storage type; NULL where N/A |
| entity_key | STRING nullable |grouped board/ID/determinant label; never user key |
| counterpart_key | STRING nullable |grouped counterpart on relation_pair only |
| bucket | INT64 nullable |values-per-user, counterparts-per-user-determinant or comparison-state code |
| metrics_json | STRING |public aggregate counters/ratios/flags/date strings only; no user-level objects |

The first12 columns form the NULL-aware composite key. Rows below also have their stated simpler keys. Do not concatenate opaque values into delimiter keys. NULL outer fields mean N/A; zero is a measured counter. Empty eligible identity populations yield no entity/mapping rows, not a uniqueness/FD PASS. Coverage rows remain available with0 counts andNULL rates.

| Row type | Additional grain/key after family/scope/event/period/month/representation | Metrics and units / denominator |
| --- | --- | --- |
| coverage |one per context;representation=N/A |counts object with total_events,identified_users,invalid_user/date_events; board/ID/class key/non-null/valid counts; ID/class,board/ID,triple joint counts;18 coverage fractions /total_events |
| presence |entity_kind=relation,direction=bit category;representation=N/A |event_count; four ID/class states, four board/ID states, eight triple states. Bits follow ID/class; board/ID; board/ID/class order respectively |
| parameter_quality |entity_kind=board/firebase_screen_id/firebase_screen_class;representation=N/A |total_events; key/non-null/valid event counts; duplicate-key events; raw parameter records; S/I/F/D slot counts; all-NULL,conflict,unexpected,blank,padding/case counters |
| numeric_quality |entity_kind=screen_id,direction=INT64/FLOAT/DOUBLE;representation=N/A |numeric/finite/NaN/Inf/fraction/negative/zero/unsafe-float counts; FLOAT64 extrema and exact INT64 extrema; no SQL14-derived screen baseline |
| entity_value |entity_kind+entity_key |event_count,distinct_users,unidentified_events,start_emissions,event-type count/set,reported-date/month counts,first/last dates; within-user/multi-date/month reuse users; repeated-start users/excess emissions |
| entity_summary |entity_kind |distinct global values;eligible events;identified user-value pairs;cross-user values/events;reused user-value pairs;repeat-start pairs/excess;multi-date/month andcross-event values |
| user_entity_hist |entity_kind+bucket(values_per_user) |user_count,eligible_events; sumuser_count=identified users with ≥1 valid entity,not all observed users; weighted bucket sum=user-value pairs |
| relation_pair |entity_kind=board_screen/screen_class;entity_key=left,counterpart_key=right |joint-valid event_count,distinct_users,unidentified_events,dates;rights_per_left/lefts_per_right |
| relation_summary |entity_kind=relation |joint-valid events,unidentified events,distinct pairs/left/right,ambiguous determinants; affected events each direction and OR-union |
| global_dependency |entity_kind=relation+direction+entity_key determinant |counterpart_count,event_count,distinct_users; global FD support |
| user_dependency_hist |entity_kind=relation+direction+bucket(counterpart_count) |number of user-scoped determinants,distinct users in bucket,eligible events; affected share uses event mass in degrees>1 /directional identified joint-event mass |
| global_temporal |entity_kind=relation+direction+entity_key determinant;month only |current degree/events/users;previous observed month;exact added/removed counterparts;observed_set_changed andunobserved_month_gap |
| user_temporal_hist |entity_kind=relation+direction+bucket(comparison_state);month only |number of user-determinants,distinct users in bucket,current eligible events;added/removed totals;no individual sets/history |

Board_screen left=board,right=screen ID; screen_class left=screen ID,right=exact class. Both directions are distinct estimands; do not sum them as disjoint event counts. `comparison_state`:0 first observation;1 stable adjacent month;3 changed adjacent month;5 stable after calendar gap;7 changed after gap. First-observation added/removed aggregates areNULL, not measured0. Previous-observed versus previous-calendar month must remain explicit.

Identifier user counts and determinant counts have different grains. In user_dependency/user_temporal histograms a user can contribute several determinants/buckets; their distinct-user fields are **not additive** across buckets. In user_entity_hist each user has one bucket per context/entity kind, so bucket counts are additive there. Named starts in entity_value are level_start orlevel_start_quickplay only, never raw session_start as a session identity.

Fixed coverage grid:37 scopes (34 events+3 families)×6 periods=222. Presence grid:888 ID/class+168 board/ID+336 triple=1,392 rows. Parameter-quality all-period rows:74 event/key +7 family/key=81; total≤486 if all monthly populations nonempty. Other output sizes are data-dependent. Month June/October are partial source months; May/November and missing observations are not invented. Exact distinct counts across months/users cannot be summed.

## Reconciliation and conservation plan

1. Source event counts for34 events exactly match CSV05 and matching CSV13 denominators; selected baseline5,697,343. Per-event identified_users should match CSV05 only under the previously observed0 invalid IDs. Family identified-users are unions, bounded by event maxima/sums and overall15,175, never sums of marginal users.
2. Board source/slot counts for6 Quickplay events reconcile to CSV13; screen ID/class counts reconcile on34 events, all raw duplicate/null/conflict/type counters exact. Equal marginal ID/class counts are not used as a shortcut for joint coverage. Monthly quality counts sum to all-period if dates valid; invalid-date exceptions must be reconciled explicitly using source date diagnostics.
3. Key/non-null/valid hierarchy;joint-valid≤each valid;presence categories independently partition total mass for each relation;N/A board fields outside Quickplay stayNULL. Missing keys versus present-all-NULL versus blank strings remain distinct. Technical-valid coverage and identified-user eligibility are separate.
4. Independent numeric slot counts exactly equal SQL13 I/F/D records; all slots retained even if invalid for mappings. SQL14 has no screen ID profile; use it for normalization methodology only. Exact INT64 extrema must not be inferred from FLOAT64 diagnostics. SQL27 provides compatible event totals for overlapping9 events, not screen/level joint missingness or screen precision evidence.
5. For each scope/period/representation/entity, sum entity_value.event_count equals its technical-valid parameter coverage. Sum per-user histogram eligible_events equals global eligible minus unidentified events;sum(bucket×user_count)=identified user-value pairs. Global values and user-value pairs are distinct counts. Raw and normalized have equal event mass, possibly different cardinality/collisions.
6. Board start emissions sum to the same eligible named-start source mass;per-user-board repeated-start excess=sum(max(starts−1,0)), not extra attempts. Users/boards reused across dates/months/events are observations. Family-level event-type sets equal unions; event-specific types≤1. Exact family distinct users and global values must be computed, not summed across events.
7. Joint board/ID and ID/class pair masses equal corresponding coverage. Pair distincts/degrees reconstruct relation_summary and both global dependency directions. Affected-either uses OR, not sum; user-scoped directional event mass equals global joint mass minus invalid-ID rows. Empty joint populations→no FD rate/semantic identity assertion.
8. Reconstruct family/global raw/normalized pair totals; monthly event/pair masses conserve all-period valid-date mass. Distinct users/IDs/boards need separate all-period queries already represented in SQL; do not add monthly counts. Histograms with multi-determinant users cannot be added as unique users.
9. Independently compare exact month sets from global pair rows;verify added/removed counts,previous observed month and gap flag. User-scoped monthly set checks remain internal server calculations and synthetic reference checks; aggregate histograms cannot independently reconstruct every user's sets. No observed change or stable subset establishes semantic stability/renaming/session identity.
10. Validate13-column schema and NULL-aware keys,all allowed row types/contexts,JSON field types,positive populated entity/mapping rows,zero/NULL distinction. Audit public output for absence of user keys or individual histories. No unknowns silently converted to clean uniqueness.

NOT VERIFIED until future execution: actual valid/joint coverage,board uniqueness/reuse,user distributions,screen precision/cardinality,user-scoped FD,monthly sets and source-grain raw independence. NOT APPLICABLE: board metrics outside Quickplay; undefined rates on empty denominators; month-change comparison for first observation. These are preparation coverage states, not fabricated empirical PASS counts.

## Synthetic and existing safety tests

[tests/test_phase2_board_screen_identity.py](../tests/test_phase2_board_screen_identity.py) contains25 offline reference tests:missing/all-NULL/duplicate/conflicting keys,unexpected types,blank strings,preserved case/padding,mixed numeric raw vsnormalized,safe integers/large exact INT64/nonfinite/fractional/zero/negative IDs,repeated starts and boards-per-user,global cross-user screen reuse with different classes,user-scoped conflicts,both board/ID directions,empty vsnonempty clean FD,invalid-ID eligibility,separate family pools,multimonth reuse,previous-observed gap,exact set additions/removals,event mass/histogram conservation,no identifiers in public fixture histograms,static SQL output/source guards.

```sh
.venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_phase2_board_screen_identity.py tests/test_floodit_bigquery.py
```

**25 new synthetic tests +22 existing mock safety tests PASS;9 parameter subtests PASS. Pytest47 passed,9 subtests passed.** Models test proposed policies, not empirical source values or execution of SQL on synthetic tables. Static guards do not replace full SQL/result privacy review. Dry Run validates SQL schema/types, not real runtime resource behavior, row counts, identity semantics or data correctness.

## Initial redesign proposal — historical; measured redesign below governs

The accepted estimate exceeds cap by68,459,344 bytes (6.375773%). No smaller query or new Dry Run was submitted. Do not raise cap, use LIMIT as a scan cap, hash user IDs and call it a storage reduction, drop required metrics or choose a sampled/date-limited analytic population.

A justified **functional/column subdivision** can preserve tasks while reducing per-query projected source fields:

| Candidate stage | Proposed full-history work | Budget/validity gate |
| --- | --- | --- |
| A:quality and global relations, no user column |all three parameter quality,joint coverage,global board↔ID and ID↔class mappings/monthly stability,all event/family contexts |same broad parameter projection as SQL27 without user_pseudo_id is expected near948,401,168 bytes; must separately Dry Run exact redesign,not claim measured SQL28A cost |
| B1:board/user entity diagnostics |board STRING+parameter key+user/event/reported calendar;all board/user frequencies,starts,reuse,month support |omit numeric payload columns only after A confirms no unexpected/conflicting board slots in the same source snapshot;separate Dry Run required |
| B2:screen/user entity diagnostics |numeric ID slots+parameter key+user/event/calendar;raw/normalized counts,user-value reuse and histograms |omit STRING payload only after A confirms no STRING/conflicting screen slots;same-snapshot gate;separate Dry Run required |
| C:user-scoped joint FD and exact monthly stability |both relations,user-scoped determinants,global-vs-user comparison and conditional selection kept |this widest source projection may still exceed cap; A/B entity aggregates cannot reconstruct these exact user-scoped relations by local addition |

A/B do **not** silently complete C. Event-name filters alone do not guarantee lower scan bytes on unclustered tables. Any assumption-based field pruning must be gated on verified technical quality and a consistent source snapshot; no zero-conflict assumption is made before execution. Per-query estimates must be checked before approval.

For C, if a purely read-only column redesign remains over cap, the scope-preserving alternative is **separately authorized private temporary staging**, not a fake merge of public histograms:read bounded source-date chunks under1GiB into narrowly normalized internal state,retain exact user/determinant/counterpart/event weights internally,then compute full-period unions/FD/reuse/month comparisons and export only the same public aggregates. This requires explicit additional authorization for temporary materialization,source-snapshot consistency,access/lifetime/cleanup and each stage's Dry Run; it is **outside current no-infrastructure/no-real-SELECT authorization** and has not been implemented. Final reads of materialized state must also be verified under cap; no cost guarantee is invented.

Splitting dates and exporting only monthly public aggregates is insufficient for exact global/users-per-ID,boards-per-user or cross-month user-scoped FD. Exporting raw/hashed user keys or individual histories to merge locally violates the output contract and is not proposed. If temporary state remains disallowed and no read-only under-cap plan is verified,keep the remaining exact diagnostics BLOCKED rather than reduce scope or silently approximate distincts.

## Files and current status

Created SQL28,this note,and synthetic tests; updated funnel methodology/progress only. F01–F57 preserved;no new empirical finding. Existing SQL/CSV,SQL27/CSV27,Phase1,infrastructure/dependencies unchanged. No SELECT/result CSV/attempt/session reconstruction/Step2C/PowerBI/git add/commit/push. **Preparation ready for review; current SQL28 is cost-blocked and must not be executed at1GiB. Stop awaiting review and separate authorization for a redesigned preparation/execution plan.**

## Cost Optimization & Redesign — measured review

**Current status: original and equivalent unified candidate exceed1GiB; only moduleA passes. Exact B/C/D remain over cap. Full pipeline is BLOCKED; no real SELECT/staging/export is authorized or executed.** All13 original row types remain specified, with lossless row/JSON-field partitioning described below. An A-only result would be partial, not completed board/screen diagnostics.

### Confirmed estimate components versus hypotheses

Source projection needs event_name,event_date,user_pseudo_id, event_params.key and its four value slots. Original SELECT carried event_params; correlated extraction selected p.value.*. All four slots are actually used: even when STRING is expected, numeric slots must be inspected for unexpected/conflicting types; numeric IDs must also check unexpected STRING. Removing a validation field would change the technical-valid subset and therefore the scientific contract. FLOAT is retained despite its measured0-byte incremental estimate.

Eight bounded **aggregate-only Dry Run probes** used the same34-label/suffix source population. Their output expressions consume source fields through counts/lengths; no raw identifiers are selected as outputs and no probe was executed. Each non-base probe adds one source projection to the common event-name filter. Differences below are observed estimate deltas, not assumptions about physical billing or produced values.

| Projection | Probe total estimated bytes | Increment beyond event_name | Interpretation |
| --- | ---: | ---: | --- |
| event_name | 93,089,198 | 93,089,198 | measured source projection |
| date | 150,089,198 | 57,000,000 | measured source projection |
| user | 286,889,198 | 193,800,000 | measured source projection |
| parameter_key | 627,659,954 | 534,570,756 | measured source projection |
| string | 273,485,988 | 180,396,790 | measured source projection |
| int | 166,174,830 | 73,085,632 | measured source projection |
| float | 93,089,198 | 0 | measured source projection |
| double | 103,347,990 | 10,258,792 | measured source projection |

The contributions sum **exactly1,142,201,168 bytes**, equal to the full query estimate. event_params.key is the largest contribution534,570,756 bytes; user_pseudo_id contributes193,800,000. Dropping user alone predicts948,401,168, then moduleA actually confirmed that estimate. These probes are diagnostic SELECT text under dry_run=True, not real analyses or data exports.

Repeated source/CTE references are therefore **not evidence of an extra byte multiplier in this estimate**. Source reuse may still affect execution time, slot use, shuffle or optimizer behavior; Dry Run provides no empirical runtime plan/resource guarantee. CTEs are logical expressions, not a materialization/cache guarantee. Merely renaming or reducing CTE count is not an established scan-byte optimization.

Observed static projection facts: every selected source field serves an original output or validity requirement; no event_timestamp,first-touch,board-level user history export or unrelated nested parameters is required. The key/string/numeric columns are nested source leaves, while key predicates select elements after logical source projection. Do not equate selected parameter-key rows with storage-byte pruning.

**Hypotheses / rejected shortcuts:** event-name/family filtering might reduce physical scans on appropriately organized data, but B's six-Quickplay restriction did not lower this source's estimate. Unused-field pruning is measured, not assumed. Replacing event_date with suffix would remove invalid-date diagnostic semantics and, even arithmetically subtracting57,000,000 bytes, leave1,085,201,168 above cap. Hashing IDs does not eliminate reading their source column and would alter exact equality if used as identity. Assuming unexpected slots absent or dropping fields based only on older marginal counts is not a generally equivalent query. No such shortcuts were applied.

### Unified exact read-only candidate

[28_board_screen_identity_optimized.sql](../sql/phase2/28_board_screen_identity_optimized.sql) moves correlated target extraction into source_events and explicitly projects key plus STRING/INT64/FLOAT/DOUBLE leaf values. The full event_params array is no longer carried through downstream CTEs. Source grain,34 events,three separate families,suffix window,normalization and output fields are unchanged. The other43 CTE bodies retain the original definitions. No source deduplication, sampling, date substitution, type-guard relaxation or approximation is introduced.

Dry Run: **1,142,201,168 bytes /1.0637577325105667GiB**, unchanged from original. This refactor clarifies projection boundaries but is not a measured cost saving. Empirical equality of results cannot be asserted without execution; the preparation evidence is structural equivalence,synthetic tests and accepted SQL types.

### Final module boundaries and costs

All modules preserve full20180612–20181003 history for their assigned original metrics. Monthly and all-period aggregates are computed independently inside SQL, never assembled by summing distinct counts. All remain read-only aggregate-only SELECT statements; no private temporary state, tables, user hashes or raw histories are created/exported.

| Variant | Responsibility | Estimated bytes | GiB | vs original | Cost gate |
| --- | --- | ---: | ---: | --- | --- |
| OriginalSQL28 |all original metrics |1,142,201,168 |1.063757733 |baseline | BLOCKED |
| Unified optimized |same contract,explicit source extraction |1,142,201,168 |1.063757733 |no saving | BLOCKED |
| [SQL28A](../sql/phase2/28a_board_screen_identity.sql) | Parameter Quality & Global Mapping, user fields deferredD | 948,401,168 | 0.883267418 | -193,800,000 bytes | PASS cap only |
| [SQL28B](../sql/phase2/28b_board_screen_identity.sql) | Board & User Diagnostics | 1,142,201,168 | 1.063757733 | +0 bytes | BLOCKED |
| [SQL28C](../sql/phase2/28c_board_screen_identity.sql) | Screen & User Diagnostics | 1,142,201,168 | 1.063757733 | +0 bytes | BLOCKED |
| [SQL28D](../sql/phase2/28d_board_screen_identity.sql) | User-scoped Joint Mapping + deferred user metrics | 1,142,201,168 | 1.063757733 | +0 bytes | BLOCKED |
| Complete A–D candidate sum | all modules required | 4,375,004,672 | 4.074540615 | 3.830328× original | **BLOCKED** |

The A–D total4,375,004,672 bytes is a hypothetical complete-run estimate, not processed/billed volume. It is3.830328× the original (+283.032761%); decomposition is not represented as a cost saving. It separates one executable-under-budget analytical subset from the remaining blockers. No B/C/D can run at1GiB. Only A passing does not authorize A execution or complete its deferred output fields.

A removes the user source column and every user-dependent expression from its dependency closure. It does **not** fill identified_users/invalid_user_events/distinct_users/unidentified_events with0 orNULL; those JSON properties are absent fragments explicitly owned byD. B andC isolate entity outputs and calculate user reuse/histograms over full history. B restricts its source to the six Quickplay events, matching the original board eligibility; its all-slot validity checks still require every nested value leaf. C retains all34 screen labels and the same unexpected-type guards. D retains exact private user-determinant grouping,set membership,monthly added/removed counts and user-related fragments of global rows. Its user keys never reach output.

### Exact mapping of all13 output row types

Outer13-column schema and NULL-aware first12-column key are unchanged. SQL file/module identity supplies fragment provenance; no raw user key is added. A+D fragments join on the **complete** outer key and deep-merge JSON objects; do not concatenate duplicate rows, sum their counters, COALESCE missing module fields or sum monthly distincts.

| Original row_type | Owner(s) | Exact coverage / assembly |
| --- | --- | --- |
| coverage | A+D |A owns all original fields/ratios except counts.identified_users and counts.invalid_user_events;D supplies exactly those two |
| presence | A |complete original categories/counters,including zero-population grid |
| parameter_quality | A |complete original raw-record/slot and technical-coverage diagnostics |
| numeric_quality | A |complete original screen numeric counts,extrema and exact INT64 extrema |
| entity_value | B orC |B for board,C for screen_id;disjoint entity-kind keys;all original metrics including distinct users/reuse |
| entity_summary | B orC |same entity partition;full-history global/user-value cardinalities retained |
| user_entity_hist | B orC |same entity partition;values-per-user histogram,not exported user lists |
| relation_pair | A+D |A owns all fields except distinct_users/unidentified_events;D supplies exactly those |
| relation_summary | A+D |A owns all fields except unidentified_events;D supplies that field |
| global_dependency | A+D |A owns counterpart_count/event_count;D supplies distinct_users |
| user_dependency_hist | D |complete original user-scoped degree histogram and exact event/user counters |
| global_temporal | A+D |A owns all original current degree/events,previous-month,set-difference and gap fields;D supplies current distinct_users |
| user_temporal_hist | D |complete original exact user-scoped set-change/gap histogram |

B/C source selection differs only by ownership of entity_kind, not by arbitrary reduced event history. Raw/normalized,all-period/month,event/family directions are retained. The mode_unknown family remains explicit heterogeneous context; there is no all-family identity pool. No event-count ratio is introduced as a replacement for unique users or FD.

[Pure offline fragment assembler](../scripts/merge_phase2_board_screen_modules.py) implements the NULL-aware composite-key join and conflict-detecting deep merge. It rejects missing required module rows,duplicate keys,wrong entity ownership,missing/extra D-deferred fields and conflicting values/types;A cannot introduce fake user zeros. No dataset I/O or API calls occur on import/call. It assembles validated rows and is **not a substitute** for original row-type payload-schema validation,source reconciliation or snapshot validation. No real module results exist and no merged result CSV is created.

### Requirement coverage matrix

| Original analytical requirement | A | B | C | D | Current execution coverage |
| --- | --- | --- | --- | --- | --- |
| original event populations/source grain/families |event/param metrics |same board population |same screen population |same joint populations |specified;not empirically executed |
| all parameter quality + raw numeric diagnostics |full |same validation predicates retained |same validation predicates retained |same validation predicates retained |A under cap;others blocked |
| joint-valid ID/class,board/ID,triple coverage |counts/presence |not replaced |not replaced |user eligibility fragments |full contract mapped |
| events/distinct users per board,boards/user,reuse |raw quality only |full exact |N/A |N/A |B blocked |
| repeated start emissions per user-board,monthly reuse |baseline quality |full exact |N/A |N/A |B blocked |
| screen IDs/users,global vsuser-value cardinality |raw quality |N/A |full exact |N/A |C blocked |
| global board↔screen and screen↔class FD |degree/pair/event mass,exact sets |N/A |N/A |global distinct-user fragments |user fields blocked |
| user-scoped FD both directions |not substituted |not substituted |not substituted |full exact |D blocked |
| raw/normalized cardinality without event loss |global relation parts |board entities |screen entities |user joint parts |planned conservation across modules |
| global exact monthly counterpart changes |full except current user count |entity support |entity support |current user count |assembled global rows blocked |
| user-scoped exact monthly counterpart changes |not inferred from global |N/A |N/A |full exact |D blocked |
| no raw/hashed user or individual history export |yes |yes |yes |yes |static/model checks only |
| all13 row types/metrics |8 full/fragment types |3 entity types |3 entity types |7 full/fragment types |not complete until all owners available |

### Cross-module reconciliation / execution prerequisites

1. Verify original payload schema/types and ownership paths **before** assembly;assert unique complete first12-column keys in every module. For the five shared row types,A andD must have identical key sets. Missing modules/fields are unavailable,not0;overlapping data must agree exactly,never last-write-wins. B/C entity keys are disjoint by entity_kind.
2. A totals reconcile to CSV05/13 baseline5,697,343 (Normal232,218;Quickplay1,353,499;mode_unknown4,111,626). Per-event raw slot counts exact to CSV13; screen numeric ranges remain new empirical diagnostics,not values supplied by SQL14/27. Presence/coverage/missing/valid categories must conserve source event mass.
3. B board entity mass must equal A board_valid_events on matching context/period; C screen entity mass must equal A screen_id_valid_events. User histograms conserve identified event mass and user-value pairs;source invalid-ID eligibility is disclosed through D/global and B/C unidentified counters. Distinct users/values are not additive across events,months orrepresentations.
4. A relation_pair event mass reconstructs A relation_summary/global_dependency event totals in each direction;D supplies exact user counts/unidentified event mass on the same pair/summary keys. D per-direction user FD histogram event mass equals A joint-valid mass minus D unidentified mass. No inference of user-scoped FD from a clean global FD or vice versa.
5. A global_temporal set-difference flags/previous observed month retain exact underlying counterpart membership; D adds current distinct users. D user_temporal remains a separate exact calculation over private user histories. Do not infer missing calendar-month sets or renaming from a stable observed comparison.
6. Compare raw/normalized event mass with identical validity rules;cardinality changes only through explicit numeric normalization. Verify0/negative IDs retained technically,string padding/case unchanged andempty joint-valid subsets unavailable. Previous synthetic cases remain applicable to all modules.
7. Full-history aggregates must be computed by each module's dedicated all_period branch. Monthly sums may check additive event mass,not full-period NDV,users-per-ID,boards-per-user orindividual monthly set histories. Local aggregates alone cannot restore omitted private joint state.
8. The same source snapshot is a prerequisite across separate jobs. Matching time bounds/SQL hashes establish logical population definitions,**not atomic snapshot consistency**. Source immutability or an explicitly reviewed consistent-read mechanism must be established before multi-job execution; matching marginal counts alone is insufficient proof. No snapshots/resources are created in this preparation. This is an execution-readiness gate,not an asserted current empirical property.
9. Integer counters require exact equality; floating ratios recompute with rel1e-12/abs1e-14;NULL versus0 andN/A context retained. Result privacy review must examine only declared public aggregates. No actual data assertions or findings are claimed by the local contract tests.

### Synthetic tests and safety

[Redesign contract tests](../tests/test_phase2_board_screen_redesign.py):17 new tests cover all13 owners,all five deferred-field splits,strict typed deep merge,missing A/D,forbidden zero fill,missing/extra D fields,disjoint entity partitions,NULL/0,duplicate rows,month/family separation,counterexample to summed monthly distincts,privacy guards,unchanged downstream unified CTEs,all-slot normalization guards and exact D set-difference state.

```sh
.venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_phase2_board_screen_redesign.py tests/test_phase2_board_screen_identity.py tests/test_floodit_bigquery.py
```

**17 redesign tests +25 prior board/screen synthetic tests +22 mock safety tests PASS;11 subtests PASS. Pytest64 passed,11 subtests passed.** The original cases cover duplicate/missing/conflicting params,mixed numeric types,safe integers,board/screen user reuse,empty vsnonempty clean FD,exact temporal additions/removals andevent/histogram conservation. Dry Runs validated types of all candidates; no test executes GoogleSQL on source or synthetic tables. No weakening of technical predicates or exact NDV occurs.

### Exact diagnostic projection SQL (Dry Run only)

These eight independent aggregate-only texts were submitted separately as Dry Runs,never as a script/SELECT execution. They are retained here because /tmp paths in the ledger are temporary.

**sql28_cost_base_event_name.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_date.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM(BYTE_LENGTH(event_date)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_double.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM((SELECT COUNTIF(p.value.double_value IS NOT NULL) FROM UNNEST(event_params) p)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_float.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM((SELECT COUNTIF(p.value.float_value IS NOT NULL) FROM UNNEST(event_params) p)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_int.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM((SELECT COUNTIF(p.value.int_value IS NOT NULL) FROM UNNEST(event_params) p)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_parameter_key.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM((SELECT SUM(BYTE_LENGTH(p.key)) FROM UNNEST(event_params) p)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_string.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM((SELECT SUM(BYTE_LENGTH(p.value.string_value)) FROM UNNEST(event_params) p)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

**sql28_cost_plus_user.sql**

```sql
SELECT SUM(BYTE_LENGTH(event_name)) AS base,SUM(BYTE_LENGTH(user_pseudo_id)) AS diagnostic
FROM `firebase-public-project.analytics_153293282.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
  AND event_name IN ('level_complete','level_end','level_fail','level_reset','level_retry','level_start','level_complete_quickplay','level_end_quickplay','level_fail_quickplay','level_reset_quickplay','level_retry_quickplay','level_start_quickplay','ad_reward','app_exception','app_update','challenge_a_friend','challenge_accepted','completed_5_levels','dynamic_link_app_open','dynamic_link_first_open','error','firebase_campaign','first_open','in_app_purchase','level_up','no_more_extra_steps','os_update','post_score','screen_view','select_content','session_start','spend_virtual_currency','use_extra_steps','user_engagement');
```

### Remaining blocker and allowed choices

Exact B/C/D still need the user column plus key/date/event name andall value slots. B's expected STRING board still checks unexpected numeric slots; C/D numeric IDs check unexpected STRING andmixed/conflicting slots. Dropping those checks or filling unused slots from assumed constants is not an unconditional equivalent implementation. Existing source probes account for the union of required projected fields,leaving68,459,344 bytes above cap for these measured designs. This is a demonstrated blocker for the prepared candidates,not a universal proof that every possible optimizer/storage design is impossible.

Further source-aware read-only redesign would require new evidence of real storage/predicate pruning or an exact equivalent field-access method; it must undergo separately reviewed Dry Runs. A gated omission of value columns would need verified zero-anomaly predicates and an immutable identical snapshot; current modules deliberately do not assume these preconditions or silently change their behavior on invalid fixtures. No under-cap complete alternative has been demonstrated.

Private temporary normalized staging could retain exact private state across bounded source chunks and produce only public final aggregates,**but it remains forbidden here** and would require explicit changed authorization plus snapshot,privacy,lifetime/cleanup andper-stage cost controls. It is not implemented. Cap increase,sampling,approximation,date-summed NDV,raw/hashed user export ormetric omission are not solutions within this task.

### Dry Run ledger / fingerprints

There were13 successful Dry Runs in this redesign turn:one unified candidate,eight diagnostic projections,four modules. Over-cap estimates are retained as BLOCKED,not passed execution checks. All used unchanged infrastructure,US,cache disabled,maximum_bytes_billed1GiB. Dry Runs incur no real SELECT/result processing; actual processed/billed/job_id fields areNULL. The historical original Dry Run was not repeated. The sum of diagnostic estimates is **not** a proposed run cost; only the A–D sum above describes the candidate decomposition.

```json
[
  {
    "sql_file": "sql/phase2/28_board_screen_identity_optimized.sql",
    "sha256": "27f18fb1bc0aa09b32f8935ed9db7b780b402cf897b5c186dc06b6626482df2f",
    "estimated_bytes": 1142201168,
    "GiB": 1.0637577325105667,
    "within_cap": false
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_base_event_name.sql",
    "sha256": "776e5b8614c898e9839f3a74350dce261570b105c123b5bf94dd99fc411a15aa",
    "estimated_bytes": 93089198,
    "GiB": 0.08669607155025005,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_date.sql",
    "sha256": "dd43515e0c519e9798f2b27246d7b6f1cea2309a69d69b668ab9125e994f1d5e",
    "estimated_bytes": 150089198,
    "GiB": 0.13978145830333233,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_double.sql",
    "sha256": "30a6a49e63e6f3188c71ddd7f7c5d23da2e7f758bc679ab826640a93bd14d1c8",
    "estimated_bytes": 103347990,
    "GiB": 0.09625031612813473,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_float.sql",
    "sha256": "084790beec95d25dbb453ac89ac52d438b896e4f16bc2cce021c0b54d18b503f",
    "estimated_bytes": 93089198,
    "GiB": 0.08669607155025005,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_int.sql",
    "sha256": "05220c2cd94e9c8f3a38c4bb998f8192dd1b26ac9bd6e8b9f4bc20766d1e3bee",
    "estimated_bytes": 166174830,
    "GiB": 0.15476237051188946,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_parameter_key.sql",
    "sha256": "fe304fe2f227258e7625e0ffcdbcc95883eee1e577b564559897af29a3a5474f",
    "estimated_bytes": 627659954,
    "GiB": 0.5845538843423128,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_string.sql",
    "sha256": "b6e96110f5c4976228f8b8c17616a8c795a68d126b0c22a2990474e21badb049",
    "estimated_bytes": 273485988,
    "GiB": 0.25470367446541786,
    "within_cap": true
  },
  {
    "sql_file": "PUBLIC_LOCAL_ARTIFACTS/sql28_cost_plus_user.sql",
    "sha256": "4948ceb56e662bad74635518e2dbc7a02995cf3bca9e94ae36dfbedd4751289f",
    "estimated_bytes": 286889198,
    "GiB": 0.2671863865107298,
    "within_cap": true
  },
  {
    "module": "A",
    "sql_file": "sql/phase2/28a_board_screen_identity.sql",
    "sha256": "77c8fcb1bc444b53777e1a4675cf991ad42090850b1608642f9fcfbdd1c94767",
    "estimated_bytes": 948401168,
    "GiB": 0.883267417550087,
    "within_cap": true
  },
  {
    "module": "B",
    "sql_file": "sql/phase2/28b_board_screen_identity.sql",
    "sha256": "5d83da234ac2a1e91d64f427f99bb075665747ccb98835b763764b6e9efac600",
    "estimated_bytes": 1142201168,
    "GiB": 1.0637577325105667,
    "within_cap": false
  },
  {
    "module": "C",
    "sql_file": "sql/phase2/28c_board_screen_identity.sql",
    "sha256": "aefe1920bccf5c9b0d4632a9acd0d7e81057525a65cadcf7fd6b3849873b99f4",
    "estimated_bytes": 1142201168,
    "GiB": 1.0637577325105667,
    "within_cap": false
  },
  {
    "module": "D",
    "sql_file": "sql/phase2/28d_board_screen_identity.sql",
    "sha256": "a620ff0e032fb21121e9a810d5932df07cbc1a85141a85fdce9afb7a739dd70b",
    "estimated_bytes": 1142201168,
    "GiB": 1.0637577325105667,
    "within_cap": false
  }
]
```

Temporary log `PUBLIC_LOCAL_ARTIFACTS/sql28_redesign_dry_runs.jsonl` contains only dry_run_succeeded statuses;no execution intent or executed jobs. Source probe SQL is reproducible with the same34-name catalog/suffix filter andone consumed source field per aggregate expression;each path/hash is in the ledger. These estimates do not certify runtime memory/slot requirements.

**This turn: real SELECT0;result CSV0;temporary staging0;Step2C0;PowerBI0;git add/commit/push0.** OriginalSQL28 andall prior SQL/CSV/infrastructure/dependencies/Phase1 unchanged. F01–F57 preserved;no new empirical finding. Stop at redesign/cost review: **no complete execution-ready pipeline under1GiB;A alone is partial and still awaits separate execution authorization.**

## Complete proposed SQL28 — same tokens as Dry Run input

```sql
-- Phase2.7 Step2B PREPARATION: board/screen diagnostics, aggregate-only.
-- No sessions/attempts/sequences/conversion. Exact source-event multiplicity.
-- Screen population:34 inventory-supported labels, split Normal/Quickplay/unknown.
-- Board population:only the six Quickplay labels. No mixed-family pool.
-- Private user keys exist only internally; no raw/hashed user or history output.
WITH event_catalog AS (
SELECT * FROM UNNEST([
    STRUCT('level_complete' AS source_event_name, 'normal' AS family),
    STRUCT('level_end' AS source_event_name, 'normal' AS family),
    STRUCT('level_fail' AS source_event_name, 'normal' AS family),
    STRUCT('level_reset' AS source_event_name, 'normal' AS family),
    STRUCT('level_retry' AS source_event_name, 'normal' AS family),
    STRUCT('level_start' AS source_event_name, 'normal' AS family),
    STRUCT('level_complete_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_end_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_fail_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_reset_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_retry_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('level_start_quickplay' AS source_event_name, 'quickplay' AS family),
    STRUCT('ad_reward' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('app_exception' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('app_update' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('challenge_a_friend' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('challenge_accepted' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('completed_5_levels' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('dynamic_link_app_open' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('dynamic_link_first_open' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('error' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('firebase_campaign' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('first_open' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('in_app_purchase' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('level_up' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('no_more_extra_steps' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('os_update' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('post_score' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('screen_view' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('select_content' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('session_start' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('spend_virtual_currency' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('use_extra_steps' AS source_event_name, 'mode_unknown' AS family),
    STRUCT('user_engagement' AS source_event_name, 'mode_unknown' AS family)
  ])
),
source_events AS (
SELECT c.family,e.event_name AS source_event_name,e.user_pseudo_id,
    e.user_pseudo_id IS NOT NULL AND TRIM(e.user_pseudo_id)!='' AS valid_user,
    IF(REGEXP_CONTAINS(COALESCE(e.event_date,''),r'^[0-9]{8}$'),
      SAFE.PARSE_DATE('%Y%m%d',e.event_date),NULL) AS reported_date,e.event_params
  FROM `firebase-public-project.analytics_153293282.events_*` e
  JOIN event_catalog c ON c.source_event_name=e.event_name
  WHERE _TABLE_SUFFIX BETWEEN '20180612' AND '20181003'
),
extracted AS (
SELECT * EXCEPT(event_params),
    ARRAY(SELECT AS STRUCT p.value.* FROM UNNEST(event_params) p WHERE p.key='board' AND family='quickplay') AS board_values,
    ARRAY(SELECT AS STRUCT p.value.* FROM UNNEST(event_params) p WHERE p.key='firebase_screen_id') AS screen_id_values,
    ARRAY(SELECT AS STRUCT p.value.* FROM UNNEST(event_params) p WHERE p.key='firebase_screen_class') AS screen_class_values
  FROM source_events
),
inspected AS (
SELECT *,
    ARRAY_LENGTH(board_values) AS board_records,
    board_values[SAFE_OFFSET(0)] AS board_v,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(board_values) v) AS board_nonnull,
    ARRAY_LENGTH(screen_id_values) AS screen_id_records,
    screen_id_values[SAFE_OFFSET(0)] AS screen_id_v,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(screen_id_values) v) AS screen_id_nonnull,
    ARRAY_LENGTH(screen_class_values) AS screen_class_records,
    screen_class_values[SAFE_OFFSET(0)] AS screen_class_v,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(screen_class_values) v) AS screen_class_nonnull
  FROM extracted
),
technical AS (
SELECT *,
    board_records=1 AND board_v.string_value IS NOT NULL AND board_v.int_value IS NULL AND board_v.float_value IS NULL AND board_v.double_value IS NULL AND TRIM(board_v.string_value)!='' AS valid_board,
    screen_class_records=1 AND screen_class_v.string_value IS NOT NULL AND screen_class_v.int_value IS NULL AND screen_class_v.float_value IS NULL AND screen_class_v.double_value IS NULL AND TRIM(screen_class_v.string_value)!='' AS valid_screen_class,
    screen_id_records=1 AND screen_id_v.string_value IS NULL AND
      (CAST(screen_id_v.int_value IS NOT NULL AS INT64)+CAST(screen_id_v.float_value IS NOT NULL AS INT64)+CAST(screen_id_v.double_value IS NOT NULL AS INT64))=1 AND (
      screen_id_v.int_value IS NOT NULL OR
      (screen_id_v.float_value IS NOT NULL AND NOT IS_NAN(screen_id_v.float_value) AND NOT IS_INF(screen_id_v.float_value)
        AND screen_id_v.float_value=TRUNC(screen_id_v.float_value) AND ABS(screen_id_v.float_value)<=9007199254740991 AND SAFE_CAST(screen_id_v.float_value AS INT64) IS NOT NULL) OR
      (screen_id_v.double_value IS NOT NULL AND NOT IS_NAN(screen_id_v.double_value) AND NOT IS_INF(screen_id_v.double_value)
        AND screen_id_v.double_value=TRUNC(screen_id_v.double_value) AND ABS(screen_id_v.double_value)<=9007199254740991 AND SAFE_CAST(screen_id_v.double_value AS INT64) IS NOT NULL)
    ) AS valid_screen_id
  FROM inspected
),
normalized AS (
SELECT *,IF(valid_user,user_pseudo_id,NULL) AS user_key,
    IF(valid_board,board_v.string_value,NULL) AS exact_board,
    IF(valid_screen_class,screen_class_v.string_value,NULL) AS exact_screen_class,
    CASE WHEN valid_screen_id THEN CASE WHEN screen_id_v.int_value IS NOT NULL THEN screen_id_v.int_value
      WHEN screen_id_v.float_value IS NOT NULL THEN SAFE_CAST(screen_id_v.float_value AS INT64)
      WHEN screen_id_v.double_value IS NOT NULL THEN SAFE_CAST(screen_id_v.double_value AS INT64) END END AS normalized_screen_id,
    CASE WHEN valid_screen_id THEN TO_JSON_STRING(STRUCT(
      CASE WHEN screen_id_v.int_value IS NOT NULL THEN 'INT64' WHEN screen_id_v.float_value IS NOT NULL THEN 'FLOAT' ELSE 'DOUBLE' END AS storage_type,
      screen_id_v.int_value AS int_value,screen_id_v.float_value AS float_value,screen_id_v.double_value AS double_value)) END AS raw_screen_id
  FROM technical
),
parameter_inspection AS (
SELECT *,ARRAY(SELECT AS STRUCT k.parameter_key,ARRAY_LENGTH(k.vals) AS parameter_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL OR v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL) FROM UNNEST(k.vals) v) AS nonnull_records,
    (SELECT COUNTIF(v.string_value IS NOT NULL) FROM UNNEST(k.vals) v) AS string_values,
    (SELECT COUNTIF(v.int_value IS NOT NULL) FROM UNNEST(k.vals) v) AS int_values,
    (SELECT COUNTIF(v.float_value IS NOT NULL) FROM UNNEST(k.vals) v) AS float_values,
    (SELECT COUNTIF(v.double_value IS NOT NULL) FROM UNNEST(k.vals) v) AS double_values,
    (SELECT COUNTIF(v.string_value IS NULL AND v.int_value IS NULL AND v.float_value IS NULL AND v.double_value IS NULL) FROM UNNEST(k.vals) v) AS all_null_records,
    (SELECT COUNTIF(CAST(v.string_value IS NOT NULL AS INT64)+CAST(v.int_value IS NOT NULL AS INT64)+CAST(v.float_value IS NOT NULL AS INT64)+CAST(v.double_value IS NOT NULL AS INT64)>1) FROM UNNEST(k.vals) v) AS conflicting_records,
    (SELECT COUNTIF(IF(k.parameter_key='firebase_screen_id',v.string_value IS NOT NULL,v.int_value IS NOT NULL OR v.float_value IS NOT NULL OR v.double_value IS NOT NULL)) FROM UNNEST(k.vals) v) AS unexpected_type_records,
    (SELECT COUNTIF(v.string_value='') FROM UNNEST(k.vals) v) AS empty_string_records,
    (SELECT COUNTIF(v.string_value!='' AND TRIM(v.string_value)='') FROM UNNEST(k.vals) v) AS whitespace_only_records,
    (SELECT COUNTIF(v.string_value!=TRIM(v.string_value)) FROM UNNEST(k.vals) v) AS trim_would_change_records,
    (SELECT COUNTIF(v.string_value!=LOWER(v.string_value)) FROM UNNEST(k.vals) v) AS lower_would_change_records,k.technically_valid
    FROM UNNEST([
    STRUCT('board' AS parameter_key,board_values AS vals,valid_board AS technically_valid),
    STRUCT('firebase_screen_id' AS parameter_key,screen_id_values AS vals,valid_screen_id AS technically_valid),
    STRUCT('firebase_screen_class' AS parameter_key,screen_class_values AS vals,valid_screen_class AS technically_valid)
    ]) k WHERE k.parameter_key!='board' OR family='quickplay') AS parameter_stats
  FROM normalized
),
scope_catalog AS (
SELECT family,'event' AS scope,source_event_name AS event_name FROM event_catalog
  UNION ALL SELECT DISTINCT family,'family',CONCAT('__',UPPER(family),'__') FROM event_catalog
),
scoped_events AS (
-- Deliberate scope/period copies start only after per-source-event extraction.
  SELECT e.*,d.scope,d.event_name,p.period_kind,p.reported_month
  FROM parameter_inspection e CROSS JOIN UNNEST([
    STRUCT('event' AS scope,e.source_event_name AS event_name),STRUCT('family',CONCAT('__',UPPER(e.family),'__'))]) d
  CROSS JOIN UNNEST([STRUCT('all_period' AS period_kind,CAST(NULL AS DATE) AS reported_month),STRUCT('month',DATE_TRUNC(e.reported_date,MONTH))]) p
  WHERE p.period_kind='all_period' OR e.reported_date IS NOT NULL
),
coverage_catalog AS (
SELECT c.*,p.period_kind,p.reported_month FROM scope_catalog c CROSS JOIN UNNEST(
    ARRAY_CONCAT([STRUCT('all_period' AS period_kind,CAST(NULL AS DATE) AS reported_month)],
      ARRAY(SELECT AS STRUCT 'month' AS period_kind,d AS reported_month FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2018-06-01',DATE '2018-10-01',INTERVAL 1 MONTH)) d))) p
),
coverage AS (
SELECT c.family,c.scope,c.event_name,c.period_kind,c.reported_month,
    COUNTIF(e.source_event_name IS NOT NULL) AS total_events,
    COUNT(DISTINCT e.user_key) AS identified_users,
    COUNTIF(e.source_event_name IS NOT NULL AND NOT e.valid_user) AS invalid_user_events,
    COUNTIF(e.source_event_name IS NOT NULL AND e.reported_date IS NULL) AS invalid_date_events,
    IF(c.family='quickplay',COUNTIF(board_records>0),NULL) AS board_key_events,
    IF(c.family='quickplay',COUNTIF(board_nonnull>0),NULL) AS board_nonnull_events,
    IF(c.family='quickplay',COUNTIF(valid_board),NULL) AS board_valid_events,
    COUNTIF(screen_id_records>0) AS screen_id_key_events,
    COUNTIF(screen_id_nonnull>0) AS screen_id_nonnull_events,
    COUNTIF(valid_screen_id) AS screen_id_valid_events,
    COUNTIF(screen_class_records>0) AS screen_class_key_events,
    COUNTIF(screen_class_nonnull>0) AS screen_class_nonnull_events,
    COUNTIF(valid_screen_class) AS screen_class_valid_events,
    COUNTIF(screen_id_records>0 AND screen_class_records>0) AS screen_class_joint_key_events,
    COUNTIF(screen_id_nonnull>0 AND screen_class_nonnull>0) AS screen_class_joint_nonnull_events,
    COUNTIF(valid_screen_id AND valid_screen_class) AS screen_class_joint_valid_events,
    IF(c.family='quickplay',COUNTIF(board_records>0 AND screen_id_records>0),NULL) AS board_screen_joint_key_events,
    IF(c.family='quickplay',COUNTIF(board_nonnull>0 AND screen_id_nonnull>0),NULL) AS board_screen_joint_nonnull_events,
    IF(c.family='quickplay',COUNTIF(valid_board AND valid_screen_id),NULL) AS board_screen_joint_valid_events,
    IF(c.family='quickplay',COUNTIF(board_records>0 AND screen_id_records>0 AND screen_class_records>0),NULL) AS triple_joint_key_events,
    IF(c.family='quickplay',COUNTIF(board_nonnull>0 AND screen_id_nonnull>0 AND screen_class_nonnull>0),NULL) AS triple_joint_nonnull_events,
    IF(c.family='quickplay',COUNTIF(valid_board AND valid_screen_id AND valid_screen_class),NULL) AS triple_joint_valid_events
  FROM coverage_catalog c LEFT JOIN scoped_events e ON c.family IS NOT DISTINCT FROM e.family AND c.scope IS NOT DISTINCT FROM e.scope AND c.event_name IS NOT DISTINCT FROM e.event_name AND c.period_kind IS NOT DISTINCT FROM e.period_kind AND c.reported_month IS NOT DISTINCT FROM e.reported_month
  GROUP BY c.family,c.scope,c.event_name,c.period_kind,c.reported_month
),
presence_categories AS (
SELECT e.*,x.relation,x.category FROM scoped_events e CROSS JOIN UNNEST([
    STRUCT('screen_class' AS relation,CONCAT(IF(screen_id_records>0,'1','0'),IF(screen_class_records>0,'1','0')) AS category),
    STRUCT('board_screen',CONCAT(IF(board_records>0,'1','0'),IF(screen_id_records>0,'1','0'))),
    STRUCT('board_screen_class',CONCAT(IF(board_records>0,'1','0'),IF(screen_id_records>0,'1','0'),IF(screen_class_records>0,'1','0')))
  ]) x WHERE x.relation='screen_class' OR family='quickplay'
),
presence_catalog AS (
SELECT c.*,r.relation,bits AS category FROM coverage_catalog c CROSS JOIN UNNEST([
    STRUCT('screen_class' AS relation,2 AS n),STRUCT('board_screen',2),STRUCT('board_screen_class',3)]) r
  CROSS JOIN UNNEST(IF(r.n=2,['00','01','10','11'],['000','001','010','011','100','101','110','111'])) bits
  WHERE r.relation='screen_class' OR c.family='quickplay'
),
presence AS (
SELECT c.family,c.scope,c.event_name,c.period_kind,c.reported_month,c.relation,c.category,COUNTIF(e.source_event_name IS NOT NULL) AS event_count
  FROM presence_catalog c LEFT JOIN presence_categories e ON c.family IS NOT DISTINCT FROM e.family AND c.scope IS NOT DISTINCT FROM e.scope AND c.event_name IS NOT DISTINCT FROM e.event_name AND c.period_kind IS NOT DISTINCT FROM e.period_kind AND c.reported_month IS NOT DISTINCT FROM e.reported_month AND c.relation=e.relation AND c.category=e.category
  GROUP BY c.family,c.scope,c.event_name,c.period_kind,c.reported_month,c.relation,c.category
),
parameter_quality AS (
SELECT family,scope,event_name,period_kind,reported_month,k.parameter_key,COUNT(*) AS total_events,
    SUM(k.parameter_records) AS parameter_record_count,
    COUNTIF(k.parameter_records>0) AS source_events_with_key,
    COUNTIF(k.parameter_records>1) AS source_events_with_repeated_key,
    COUNTIF(k.nonnull_records>0) AS source_events_nonnull,
    COUNTIF(k.technically_valid) AS technically_valid_events,
    SUM(k.string_values) AS non_null_string_count,
    SUM(k.int_values) AS non_null_int_count,
    SUM(k.float_values) AS non_null_float_count,
    SUM(k.double_values) AS non_null_double_count,
    SUM(k.all_null_records) AS all_null_value_count,
    SUM(k.conflicting_records) AS multiple_type_value_count,
    SUM(k.unexpected_type_records) AS unexpected_type_records,
    SUM(k.empty_string_records) AS empty_string_records,
    SUM(k.whitespace_only_records) AS whitespace_only_records,
    SUM(k.trim_would_change_records) AS trim_would_change_records,
    SUM(k.lower_would_change_records) AS lower_would_change_records
  FROM scoped_events CROSS JOIN UNNEST(parameter_stats) k GROUP BY family,scope,event_name,period_kind,reported_month,k.parameter_key
),
numeric_slots AS (
-- Independent raw-slot branch; no technical exclusions or slot COALESCE.
  SELECT family,scope,event_name,period_kind,reported_month,slot.storage_type,slot.x,slot.exact_int FROM scoped_events CROSS JOIN UNNEST(screen_id_values) v
  CROSS JOIN UNNEST([STRUCT('INT64' AS storage_type,CAST(v.int_value AS FLOAT64) AS x,v.int_value AS exact_int),STRUCT('FLOAT',v.float_value,CAST(NULL AS INT64)),STRUCT('DOUBLE',v.double_value,CAST(NULL AS INT64))]) slot
  WHERE slot.x IS NOT NULL
),
numeric_quality AS (
SELECT family,scope,event_name,period_kind,reported_month,storage_type,COUNT(*) AS numeric_value_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x)) AS finite_count,
    COUNTIF(IS_NAN(x)) AS nan_count,COUNTIF(IS_INF(x)) AS infinity_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x) AND x!=TRUNC(x)) AS fractional_count,
    COUNTIF(NOT IS_NAN(x) AND NOT IS_INF(x) AND x<0) AS negative_count,
    COUNTIF(x=0) AS zero_count,
    COUNTIF(storage_type!='INT64' AND NOT IS_NAN(x) AND NOT IS_INF(x) AND ABS(x)>9007199254740991) AS unsafe_float_range_count,
    MIN(IF(NOT IS_NAN(x) AND NOT IS_INF(x),x,NULL)) AS min_finite,
    MAX(IF(NOT IS_NAN(x) AND NOT IS_INF(x),x,NULL)) AS max_finite,
    MIN(exact_int) AS exact_int_min,MAX(exact_int) AS exact_int_max
  FROM numeric_slots GROUP BY family,scope,event_name,period_kind,reported_month,storage_type
),
represented_events AS (
SELECT e.*,r.representation,r.screen_key FROM scoped_events e CROSS JOIN UNNEST([
    STRUCT('raw' AS representation,e.raw_screen_id AS screen_key),STRUCT('normalized',CAST(e.normalized_screen_id AS STRING))]) r
),
entity_occurrences AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,source_event_name,reported_date,user_key,v.entity_kind,v.entity_key,
    source_event_name IN ('level_start_quickplay','level_start') AS is_start
  FROM represented_events CROSS JOIN UNNEST([
    STRUCT('board' AS entity_kind,exact_board AS entity_key,valid_board AND family='quickplay' AS included),
    STRUCT('screen_id',screen_key,valid_screen_id)]) v WHERE v.included
),
entity_user_counts AS (
-- PRIVATE: never exported; NULL user bucket is excluded from user-scoped metrics.
  SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,user_key,COUNT(*) AS event_count,COUNTIF(is_start) AS start_emissions,
    COUNT(DISTINCT reported_date) AS reported_dates,COUNT(DISTINCT DATE_TRUNC(reported_date,MONTH)) AS reported_months
  FROM entity_occurrences GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,user_key
),
entity_reuse AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,
    COUNTIF(user_key IS NOT NULL AND event_count>1) AS within_user_reuse_users,
    COUNTIF(user_key IS NOT NULL AND start_emissions>1) AS repeated_start_users,
    SUM(IF(user_key IS NOT NULL,GREATEST(start_emissions-1,0),0)) AS repeated_start_excess_emissions,
    COUNTIF(user_key IS NOT NULL AND reported_dates>1) AS multi_reported_date_users,
    COUNTIF(user_key IS NOT NULL AND reported_months>1) AS multi_reported_month_users
  FROM entity_user_counts GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key
),
entity_values AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key,COUNT(*) AS event_count,COUNT(DISTINCT user_key) AS distinct_users,
    COUNTIF(user_key IS NULL) AS unidentified_events,COUNTIF(is_start) AS start_emissions,
    COUNT(DISTINCT source_event_name) AS observed_event_types,
    TO_JSON_STRING(ARRAY_AGG(DISTINCT source_event_name ORDER BY source_event_name)) AS event_type_set,
    COUNT(DISTINCT reported_date) AS reported_dates,COUNT(DISTINCT DATE_TRUNC(reported_date,MONTH)) AS reported_months,MIN(reported_date) AS first_reported_date,MAX(reported_date) AS last_reported_date
  FROM entity_occurrences GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key
),
entity_diagnostics AS (
SELECT v.*,r.* EXCEPT(family,scope,event_name,period_kind,reported_month,representation,entity_kind,entity_key) FROM entity_values v JOIN entity_reuse r ON v.family IS NOT DISTINCT FROM r.family AND v.scope IS NOT DISTINCT FROM r.scope AND v.event_name IS NOT DISTINCT FROM r.event_name AND v.period_kind IS NOT DISTINCT FROM r.period_kind AND v.reported_month IS NOT DISTINCT FROM r.reported_month AND v.representation IS NOT DISTINCT FROM r.representation AND v.entity_kind IS NOT DISTINCT FROM r.entity_kind AND v.entity_key IS NOT DISTINCT FROM r.entity_key
),
entity_summary AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,COUNT(*) AS distinct_values,SUM(event_count) AS eligible_events,
    SUM(unidentified_events) AS unidentified_events,SUM(distinct_users) AS identified_user_value_pairs,
    SUM(multi_reported_month_users) AS multi_month_user_value_pairs,COUNTIF(reported_months>1) AS multi_month_values,
    COUNTIF(distinct_users>1) AS cross_user_values,SUM(IF(distinct_users>1,event_count,0)) AS events_on_cross_user_values,
    SUM(within_user_reuse_users) AS reused_user_value_pairs,SUM(repeated_start_users) AS repeated_start_user_value_pairs,
    SUM(repeated_start_excess_emissions) AS repeated_start_excess_emissions,
    COUNTIF(reported_dates>1) AS multi_date_values,COUNTIF(observed_event_types>1) AS cross_event_type_values
  FROM entity_diagnostics GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind
),
per_user_entity_counts AS (
-- PRIVATE: only histogram of values-per-user is exported.
  SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,user_key,COUNT(*) AS values_per_user,SUM(event_count) AS eligible_events
  FROM entity_user_counts WHERE user_key IS NOT NULL GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,user_key
),
user_entity_hist AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,entity_kind,values_per_user,COUNT(*) AS user_count,SUM(eligible_events) AS eligible_events
  FROM per_user_entity_counts GROUP BY family,scope,event_name,period_kind,reported_month,representation,entity_kind,values_per_user
),
relations AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,source_event_name,reported_date,user_key,r.relation,r.left_key,r.right_key
  FROM represented_events CROSS JOIN UNNEST([
    STRUCT('board_screen' AS relation,exact_board AS left_key,screen_key AS right_key,valid_board AND valid_screen_id AND family='quickplay' AS included),
    STRUCT('screen_class',screen_key,exact_screen_class,valid_screen_id AND valid_screen_class)]) r WHERE r.included
),
relation_pairs AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,left_key,right_key,COUNT(*) AS event_count,COUNT(DISTINCT user_key) AS distinct_users,
    COUNTIF(user_key IS NULL) AS unidentified_events,COUNT(DISTINCT reported_date) AS reported_dates
  FROM relations GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,left_key,right_key
),
pair_degrees AS (
SELECT *,COUNT(*) OVER(PARTITION BY family,scope,event_name,period_kind,reported_month,representation,relation,left_key) AS rights_per_left,
    COUNT(*) OVER(PARTITION BY family,scope,event_name,period_kind,reported_month,representation,relation,right_key) AS lefts_per_right FROM relation_pairs
),
relation_summary AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,SUM(event_count) AS joint_valid_events,SUM(unidentified_events) AS unidentified_events,
    COUNT(*) AS distinct_pairs,COUNT(DISTINCT left_key) AS distinct_left,COUNT(DISTINCT right_key) AS distinct_right,
    COUNT(DISTINCT IF(rights_per_left>1,left_key,NULL)) AS ambiguous_left,
    COUNT(DISTINCT IF(lefts_per_right>1,right_key,NULL)) AS ambiguous_right,
    SUM(IF(rights_per_left>1,event_count,0)) AS events_affected_left,
    SUM(IF(lefts_per_right>1,event_count,0)) AS events_affected_right,
    SUM(IF(rights_per_left>1 OR lefts_per_right>1,event_count,0)) AS events_affected_either
  FROM pair_degrees GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation
),
dependency_atoms AS (
SELECT r.*,d.direction,d.determinant,d.counterpart FROM relations r CROSS JOIN UNNEST([
    STRUCT('left_to_right' AS direction,r.left_key AS determinant,r.right_key AS counterpart),
    STRUCT('right_to_left',r.right_key,r.left_key)]) d
),
global_dependencies AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,COUNT(DISTINCT counterpart) AS counterpart_count,COUNT(*) AS event_count,
    COUNT(DISTINCT user_key) AS distinct_users
  FROM dependency_atoms GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant
),
user_dependencies AS (
-- PRIVATE determinant includes exact user; no identifier or individual set is exported.
  SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,user_key,determinant,COUNT(DISTINCT counterpart) AS counterpart_count,COUNT(*) AS event_count
  FROM dependency_atoms WHERE user_key IS NOT NULL GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,user_key,determinant
),
user_dependency_hist AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,counterpart_count,COUNT(*) AS user_determinants,
    COUNT(DISTINCT user_key) AS distinct_users,SUM(event_count) AS eligible_events
  FROM user_dependencies GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,counterpart_count
),
global_sets AS (
SELECT DISTINCT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,counterpart FROM dependency_atoms WHERE period_kind='month'
),
global_base AS (
SELECT *,LAG(reported_month) OVER(PARTITION BY family,scope,event_name,representation,relation,direction,determinant ORDER BY reported_month) AS previous_observed_month FROM global_dependencies WHERE period_kind='month'
),
global_differences AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,SUM(added) AS added_counterparts,SUM(removed) AS removed_counterparts FROM (
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,CAST(prev.counterpart IS NULL AS INT64) AS added,0 AS removed FROM global_base b JOIN global_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND cur.reported_month=b.reported_month LEFT JOIN global_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND prev.reported_month=b.previous_observed_month AND prev.counterpart=cur.counterpart WHERE b.previous_observed_month IS NOT NULL
    UNION ALL
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,0,CAST(cur.counterpart IS NULL AS INT64) FROM global_base b JOIN global_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND prev.reported_month=b.previous_observed_month LEFT JOIN global_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND cur.reported_month=b.reported_month AND cur.counterpart=prev.counterpart WHERE b.previous_observed_month IS NOT NULL
  ) GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant
),
global_temporal AS (
SELECT b.*,d.added_counterparts,d.removed_counterparts FROM global_base b LEFT JOIN global_differences d ON b.family IS NOT DISTINCT FROM d.family AND b.scope IS NOT DISTINCT FROM d.scope AND b.event_name IS NOT DISTINCT FROM d.event_name AND b.period_kind IS NOT DISTINCT FROM d.period_kind AND b.reported_month IS NOT DISTINCT FROM d.reported_month AND b.representation IS NOT DISTINCT FROM d.representation AND b.relation IS NOT DISTINCT FROM d.relation AND b.direction IS NOT DISTINCT FROM d.direction AND b.determinant IS NOT DISTINCT FROM d.determinant
),
user_sets AS (
SELECT DISTINCT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,user_key,counterpart FROM dependency_atoms WHERE period_kind='month' AND user_key IS NOT NULL
),
user_base AS (
SELECT *,LAG(reported_month) OVER(PARTITION BY family,scope,event_name,representation,relation,direction,determinant,user_key ORDER BY reported_month) AS previous_observed_month FROM user_dependencies WHERE period_kind='month'
),
user_differences AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,user_key,SUM(added) AS added_counterparts,SUM(removed) AS removed_counterparts FROM (
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,b.user_key,CAST(prev.counterpart IS NULL AS INT64) AS added,0 AS removed FROM user_base b JOIN user_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND b.user_key IS NOT DISTINCT FROM cur.user_key AND cur.reported_month=b.reported_month LEFT JOIN user_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND b.user_key IS NOT DISTINCT FROM prev.user_key AND prev.reported_month=b.previous_observed_month AND prev.counterpart=cur.counterpart WHERE b.previous_observed_month IS NOT NULL
    UNION ALL
    SELECT b.family,b.scope,b.event_name,b.period_kind,b.reported_month,b.representation,b.relation,b.direction,b.determinant,b.user_key,0,CAST(cur.counterpart IS NULL AS INT64) FROM user_base b JOIN user_sets prev ON b.family IS NOT DISTINCT FROM prev.family AND b.scope IS NOT DISTINCT FROM prev.scope AND b.event_name IS NOT DISTINCT FROM prev.event_name AND b.representation IS NOT DISTINCT FROM prev.representation AND b.relation IS NOT DISTINCT FROM prev.relation AND b.direction IS NOT DISTINCT FROM prev.direction AND b.determinant IS NOT DISTINCT FROM prev.determinant AND b.user_key IS NOT DISTINCT FROM prev.user_key AND prev.reported_month=b.previous_observed_month LEFT JOIN user_sets cur ON b.family IS NOT DISTINCT FROM cur.family AND b.scope IS NOT DISTINCT FROM cur.scope AND b.event_name IS NOT DISTINCT FROM cur.event_name AND b.representation IS NOT DISTINCT FROM cur.representation AND b.relation IS NOT DISTINCT FROM cur.relation AND b.direction IS NOT DISTINCT FROM cur.direction AND b.determinant IS NOT DISTINCT FROM cur.determinant AND b.user_key IS NOT DISTINCT FROM cur.user_key AND cur.reported_month=b.reported_month AND cur.counterpart=prev.counterpart WHERE b.previous_observed_month IS NOT NULL
  ) GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,determinant,user_key
),
user_temporal AS (
SELECT b.*,d.added_counterparts,d.removed_counterparts FROM user_base b LEFT JOIN user_differences d ON b.family IS NOT DISTINCT FROM d.family AND b.scope IS NOT DISTINCT FROM d.scope AND b.event_name IS NOT DISTINCT FROM d.event_name AND b.period_kind IS NOT DISTINCT FROM d.period_kind AND b.reported_month IS NOT DISTINCT FROM d.reported_month AND b.representation IS NOT DISTINCT FROM d.representation AND b.relation IS NOT DISTINCT FROM d.relation AND b.direction IS NOT DISTINCT FROM d.direction AND b.determinant IS NOT DISTINCT FROM d.determinant AND b.user_key IS NOT DISTINCT FROM d.user_key
),
user_temporal_flags AS (
SELECT *,CASE WHEN previous_observed_month IS NULL THEN 0 ELSE
    1+2*CAST(added_counterparts>0 OR removed_counterparts>0 AS INT64)+4*CAST(DATE_DIFF(reported_month,previous_observed_month,MONTH)>1 AS INT64) END AS comparison_state
  FROM user_temporal
),
user_temporal_hist AS (
SELECT family,scope,event_name,period_kind,reported_month,representation,relation,direction,comparison_state,COUNT(*) AS user_determinants,
    COUNT(DISTINCT user_key) AS distinct_users,SUM(event_count) AS eligible_events,
    SUM(added_counterparts) AS added_counterparts,SUM(removed_counterparts) AS removed_counterparts
  FROM user_temporal_flags GROUP BY family,scope,event_name,period_kind,reported_month,representation,relation,direction,comparison_state
),
output AS (
SELECT 'coverage' AS row_type,family,scope,event_name,period_kind,reported_month,'not_applicable' AS representation,'not_applicable' AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(c AS counts,SAFE_DIVIDE(board_key_events,total_events) AS board_key_events_coverage,SAFE_DIVIDE(board_nonnull_events,total_events) AS board_nonnull_events_coverage,SAFE_DIVIDE(board_valid_events,total_events) AS board_valid_events_coverage,SAFE_DIVIDE(screen_id_key_events,total_events) AS screen_id_key_events_coverage,SAFE_DIVIDE(screen_id_nonnull_events,total_events) AS screen_id_nonnull_events_coverage,SAFE_DIVIDE(screen_id_valid_events,total_events) AS screen_id_valid_events_coverage,SAFE_DIVIDE(screen_class_key_events,total_events) AS screen_class_key_events_coverage,SAFE_DIVIDE(screen_class_nonnull_events,total_events) AS screen_class_nonnull_events_coverage,SAFE_DIVIDE(screen_class_valid_events,total_events) AS screen_class_valid_events_coverage,SAFE_DIVIDE(screen_class_joint_key_events,total_events) AS screen_class_joint_key_events_coverage,SAFE_DIVIDE(screen_class_joint_nonnull_events,total_events) AS screen_class_joint_nonnull_events_coverage,SAFE_DIVIDE(screen_class_joint_valid_events,total_events) AS screen_class_joint_valid_events_coverage,SAFE_DIVIDE(board_screen_joint_key_events,total_events) AS board_screen_joint_key_events_coverage,SAFE_DIVIDE(board_screen_joint_nonnull_events,total_events) AS board_screen_joint_nonnull_events_coverage,SAFE_DIVIDE(board_screen_joint_valid_events,total_events) AS board_screen_joint_valid_events_coverage,SAFE_DIVIDE(triple_joint_key_events,total_events) AS triple_joint_key_events_coverage,SAFE_DIVIDE(triple_joint_nonnull_events,total_events) AS triple_joint_nonnull_events_coverage,SAFE_DIVIDE(triple_joint_valid_events,total_events) AS triple_joint_valid_events_coverage)) AS metrics_json FROM coverage c
  UNION ALL
  SELECT 'presence' AS row_type,family,scope,event_name,period_kind,reported_month,'not_applicable' AS representation,relation AS entity_kind,category AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(event_count)) AS metrics_json FROM presence p
  UNION ALL
  SELECT 'parameter_quality' AS row_type,family,scope,event_name,period_kind,reported_month,'not_applicable' AS representation,parameter_key AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(p) AS metrics_json FROM parameter_quality p
  UNION ALL
  SELECT 'numeric_quality' AS row_type,family,scope,event_name,period_kind,reported_month,'not_applicable' AS representation,'screen_id' AS entity_kind,storage_type AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(n) AS metrics_json FROM numeric_quality n
  UNION ALL
  SELECT 'entity_value' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,entity_kind AS entity_kind,CAST(NULL AS STRING) AS direction,entity_key AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(event_count,distinct_users,unidentified_events,start_emissions,observed_event_types,event_type_set,reported_dates,reported_months,first_reported_date,last_reported_date,within_user_reuse_users,repeated_start_users,repeated_start_excess_emissions,multi_reported_date_users,multi_reported_month_users)) AS metrics_json FROM entity_diagnostics d
  UNION ALL
  SELECT 'entity_summary' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,entity_kind AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(s) AS metrics_json FROM entity_summary s
  UNION ALL
  SELECT 'user_entity_hist' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,entity_kind AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,values_per_user AS bucket,
    TO_JSON_STRING(STRUCT(user_count,eligible_events)) AS metrics_json FROM user_entity_hist h
  UNION ALL
  SELECT 'relation_pair' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,CAST(NULL AS STRING) AS direction,left_key AS entity_key,right_key AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(event_count,distinct_users,unidentified_events,reported_dates,rights_per_left,lefts_per_right)) AS metrics_json FROM pair_degrees p
  UNION ALL
  SELECT 'relation_summary' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,CAST(NULL AS STRING) AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(s) AS metrics_json FROM relation_summary s
  UNION ALL
  SELECT 'global_dependency' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,determinant AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(counterpart_count,event_count,distinct_users)) AS metrics_json FROM global_dependencies d
  UNION ALL
  SELECT 'user_dependency_hist' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,counterpart_count AS bucket,
    TO_JSON_STRING(STRUCT(user_determinants,distinct_users,eligible_events)) AS metrics_json FROM user_dependency_hist h
  UNION ALL
  SELECT 'global_temporal' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,determinant AS entity_key,CAST(NULL AS STRING) AS counterpart_key,CAST(NULL AS INT64) AS bucket,
    TO_JSON_STRING(STRUCT(counterpart_count,event_count,distinct_users,previous_observed_month,added_counterparts,removed_counterparts,IF(previous_observed_month IS NULL,NULL,added_counterparts>0 OR removed_counterparts>0) AS observed_set_changed,IF(previous_observed_month IS NULL,NULL,DATE_DIFF(reported_month,previous_observed_month,MONTH)>1) AS unobserved_month_gap)) AS metrics_json FROM global_temporal t
  UNION ALL
  SELECT 'user_temporal_hist' AS row_type,family,scope,event_name,period_kind,reported_month,representation AS representation,relation AS entity_kind,direction AS direction,CAST(NULL AS STRING) AS entity_key,CAST(NULL AS STRING) AS counterpart_key,comparison_state AS bucket,
    TO_JSON_STRING(STRUCT(user_determinants,distinct_users,eligible_events,added_counterparts,removed_counterparts)) AS metrics_json FROM user_temporal_hist h
)
SELECT * FROM output
ORDER BY row_type,family,scope,event_name,period_kind,reported_month,representation,
  entity_kind,direction,entity_key,counterpart_key,bucket;
```

## Exact Pipeline Feasibility Review — no new jobs (2026-12-08)

This section governs the architectural decision after the measured redesign above. **No SQL variant was edited or submitted during this review. New SELECTs, Dry Runs, metadata SQL, writes, staging and exports: zero.** Cost projections below reuse the eight existing projection probes and receipts; they are arithmetic scenarios, not accepted query estimates. The 1 GiB cap is unchanged. Original 13 row types, their JSON fields, populations, exactness and normalization remain mandatory.

### Evidence boundary and historical invariants

Offline re-read of CSV09: 114 daily rows, 5,700,000 source events; zero invalid reported dates and zero `event_date IS DISTINCT FROM _TABLE_SUFFIX`. SQL09 tests these properties on the entire suffix interval, without an event-name filter. Therefore date equivalence covered the whole required 34-event population **at the historical SQL09 read**, not necessarily at a future read.

CSV13 historical parameter records:

| Parameter / inventory population | Key-bearing events | STRING | INT64 | FLOAT | DOUBLE | All-null / multiple slots / repeated keys |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| board, all 8 inventory event labels | 1,354,028 | 1,354,028 | 0 | 0 | 0 | 0 / 0 / 0 |
| board, only 6 required Quickplay labels | 1,353,499 | 1,353,499 | 0 | 0 | 0 | 0 / 0 / 0 |
| firebase_screen_id, 34 labels | 5,569,876 | 0 | 5,186,729 | 0 | 383,147 | 0 / 0 / 0 |
| firebase_screen_class, 34 labels | 5,569,876 | 5,569,876 | 0 | 0 | 0 | 0 / 0 / 0 |

These are historical marginal counts, not SQL28 joint-valid populations. They neither prove nonblank strings nor safe numeric integrality/range nor same-record overlap. CSV14 did not audit screen IDs; its level/score numeric rules cannot certify screen IDs. CSV27 supplies no board/screen identity proof. No source immutability contract or pinned cross-query snapshot has been established locally.

### Validation-first B/C: conditional eligibility proof

Let the original board eligibility be exactly one board key, exactly one non-null slot, that slot STRING, and a nonblank STRING. Let the original screen eligibility be exactly one ID key, exactly one non-null numeric slot, no STRING, and the original safe-integer rules. Missing keys remain missing; duplicate keys remain invalid, including identical duplicates. No case/whitespace normalization is introduced for board/class; TRIM is only the nonblank predicate. Negative/zero numeric IDs remain technically eligible under the existing rules.

**B, STRING-only board projection.** A preceding complete quality gate must establish zero non-null INT/FLOAT/DOUBLE board slots on every source record in the six-event population, including duplicate-key and otherwise invalid records. Conditional on this invariant, the omitted numeric slots cannot supply an unexpected value or a conflicting slot. B must still extract all board key occurrences, count duplicates, check STRING nullness and blankness, retain invalid user/date handling, and preserve source-event mass. It must not choose an arbitrary first value. Gate failure or an unknown gate means no narrower B execution; it does not mean imputation of NULLs. A's parameter-quality counters can support this gate when all expected contexts/denominators are reconciled.

**C, numeric-only screen projection.** The gate must establish zero non-null STRING slots for the screen-ID key across all 34 selected labels, including malformed records. C retains INT/FLOAT/DOUBLE, every key occurrence, duplicate/multiple-numeric-slot checks, finite/integral/safe-range checks and typed raw versus normalized representations. INT64 retains its exact range; FLOAT/DOUBLE require the existing conservative 2^53−1 bound and safe cast. Removing STRING payload is equivalent only under the gate; removing DOUBLE because Quickplay used INT64 historically would be incorrect for the full screen population. Screen-class STRING data are unnecessary for C's three screen-entity row types, but remain necessary for A/D relation diagnostics.

The proof is conditional on the gate, not on observed historical zeros. Formally, on a fixed source S, if the gate is true for every record, narrow and original eligibility predicates coincide record by record; all retained identifiers, weights, dates and raw storage tags must then coincide as well. If a single counterexample exists, that equivalence has not been established. Cross-module source counts alone cannot prove it.

### Snapshot and reproducibility prerequisites

A then B/C are separate jobs, with no atomic snapshot just because suffixes are from 2018. A future validation-first execution needs an enforceable immutable source/version or a common pinned read point for **all** gates and consumers. Record the full table manifest, schemas, read point, SQL/lookup hashes and receipts; metadata timestamps/counts are useful drift indicators but are not a mathematical immutability guarantee. Recheck after a failure or changed source; never reuse an old passing gate indiscriminately.

BigQuery supports point-in-time reads only within the applicable time-travel window; the dates encoded in table names are not historical snapshot versions. Compatibility of the current wildcard form with a proposed pinning strategy, per-table version availability and any required explicit table expansion remain **NOT VERIFIED**; do not assume that appending a time-travel clause to SQL28 works. A pinning redesign would need separate review and future preflight. [Historical-read documentation](https://docs.cloud.google.com/bigquery/docs/access-historical-data).

A privately materialized immutable state would solve downstream consistency only after all source chunks themselves have been read consistently. Chunking alone does not establish a common source snapshot. It also introduces a new write authorization and storage/privacy obligations.

### Exact D: what is and is not presently feasible

The existing D requires key, STRING (board/class), numeric slots (screen ID), user and reported date. Neither actual INT64 nor DOUBLE can be removed unconditionally; the measured FLOAT contribution is zero. Exact distinct users, user-scoped functional dependencies and counterpart-set temporal diagnostics cannot be reconstructed by summing monthly distincts or by merging only global marginals.

**Suffix substitution:** CSV09 proves historical equivalence for all source rows, including the selected population, but not present-source equivalence. Without that proof at the common read point, replacing event_date loses the specified reported-calendar semantics and invalid/mismatch handling. Even assuming equivalence and zero additional suffix cost, subtracting 57,000,000 bytes gives **1,085,201,168 bytes = 1.010672346 GiB**, still **11,459,344 bytes over cap**. Thus it is not a sufficient solution, even conditionally. This is projection arithmetic, not a new Dry Run or a universal lower-bound theorem for every possible query plan.

**Additional conditional read-only route — lossless lookup factorization.** A future A result may permit a narrower D to retain only numeric screen parameters, user, event name and reported date, with an aggregate lookup supplied as exact query constants. This possibility is not implemented or empirically verified:

1. In every required family/event context, prove equality of the relevant individual technically-valid and joint-valid source-event sets. Count equality is sufficient only where set inclusion is guaranteed by definition: e.g. joint-valid is a subset of ID-valid, and both counts are equal. For board relations, also require board-valid events to belong to that same set; for class relations require class-valid equality. Verify all-period and monthly reconciliation, and preserve invalid-date handling. Equal key marginals are insufficient.
2. Prove that each eligible screen ID determines exactly one board in Quickplay and exactly one screen class in its applicable family over the whole period. Preserve original raw STRING values and prove the required dependencies for **both typed raw and normalized** IDs. Family separation remains mandatory. Zero joint population is not a passing identity proof.
3. Export only A's already allowed aggregate mappings; freeze a complete, unique lookup with provenance and a hash. Reconstruct determinants/counterparts inside a future numeric-only D, retaining exact ID values and user strings privately. Reverse directions may be many-to-one: calculate their per-user degrees and temporal sets exactly after applying the lookup; do not infer them from the forward dependency.
4. Account separately for all-source coverage user counters, invalid users, each representation's eligibility and all five shared A/D payloads. Validate all 13 row types/keys against the original contract. If a missing-parameter subset, ambiguous mapping or raw/normalized inconsistency prevents exact reconstruction, fail closed. No record may be silently dropped to make the factorization work.

Under all those strong conditions a numeric-only D could have the same **projected** 961,804,378-byte source footprint as narrow C, plus any unmeasured planning effects from lookup constants. A may falsify these conditions; no mapping result exists yet. Query text size, constant-lookup practicality, snapshot enforcement, exact output equivalence and a future Dry Run remain blockers. This is a conditional research avenue, not a claim that D currently passes. General D without these invariants still has no demonstrated under-cap design.

### Cost and feasibility decision matrix

M = previously measured Dry Run; P = arithmetic prediction from those probes; U = unmeasured/unknown. GiB = bytes / 2^30. Predictions require future separate authorization and Dry Runs before execution.

| Option | Per-query bytes / GiB | Full-pipeline cumulative bytes / GiB | Exactness / completeness | Decision |
| --- | --- | --- | --- | --- |
| Original or unified SQL28 (M) | 1,142,201,168 / 1.063757733 | same for one query | full contract structurally preserved | BLOCKED by cap |
| Existing A–D (M) | A 948,401,168 / 0.883267418; B/C/D each 1,142,201,168 / 1.063757733 | 4,375,004,672 / 4.074540615 | full only after complete A/D merge, consistent source | only A passes; pipeline BLOCKED |
| Validation-first B (P) | 1,058,856,744 / 0.986137189 | A+B+C subtotal below; not a pipeline alone | exact only under board slot gate + snapshot | candidate, NOT VERIFIED; 14,885,080-byte headroom |
| Validation-first C (P) | 961,804,378 / 0.895750130 | A+narrow B+narrow C: 2,969,062,290 / 2.765154736 | exact only under screen STRING gate + snapshot | candidate, NOT VERIFIED |
| A+narrow B/C+original D (mixed M/P) | D still 1,142,201,168 / 1.063757733 | 4,111,263,458 / 3.828912469 | would preserve scope if gated/synchronized | BLOCKED by D |
| Same with suffix D (P) | D 1,085,201,168 / 1.010672346 | 4,054,263,458 / 3.775827082 | additionally requires date equivalence | still BLOCKED |
| A+narrow B/C+factorized D (P) | D source projection 961,804,378 / 0.895750130 | 3,930,866,668 / 3.660904866 | only under all lossless lookup/eligibility/snapshot conditions | unverified conditional candidate, not gate acceptance |
| Script/session temporary staging (U) | source chunks and downstream reads unknown | source scan + every staging read + possible re-reads, unknown | potentially exact, no monthly NDV summation | current runner incompatible; no cost-certified design |
| Private expiring destination shards (U) | each extraction and downstream SELECT must independently pass 1 GiB | extraction full projection roughly original scan as a planning scenario, plus all staging reads/rounding; total unknown | potentially full exact pipeline | platform candidate; IAM/quota/snapshot/cost NOT VERIFIED |

The factorized-D total above is source-projection arithmetic only; it is not an executable estimate. No new query was prepared to claim that price. A is included once as a gate, never charged twice in these comparisons. A-only is not analytical completion.

| Option | Reproducibility | Privacy | Complexity | Sandbox compatibility |
| --- | --- | --- | --- | --- |
| Original/unified/existing A–D | SQL/receipts available; cross-job consistency still needed | aggregate export only | existing implementation | SELECT supported, local cap blocks required jobs |
| Gated B/C and conditional D lookup | pin gates, source and lookup together; stale zeros invalid | users internal only; lookup contains allowed aggregate identifiers | medium for B/C, high for D proof | SELECT-based design plausible; actual narrower jobs untested |
| Script/session temporary state | lifetime/session continuity complicates recovery | creator-scoped temporary data, no raw export | high; script dry-run limitations | not categorically prohibited by cited Sandbox docs, but account support unverified; incompatible with current safety path |
| Expiring destination shards | explicit manifest, immutable shards, deterministic retries/checksums | private dataset contains actual pseudonymous IDs; restrict access | high; new write safety path and cleanup | destination writes are a documented feature; Sandbox feasibility conditional, not a verified permission/quota test |

### Private staging — design only, no resources created

**Documented platform facts.** Sandbox needs no billing account. Current official limits state **10 GiB lifetime storage, not refunded by deletion**, 1 TiB processed queries/month, and automatic 60-day expiry for tables/views/partitions. DML and streaming are unsupported; do not propose SQL INSERT/MERGE/UPDATE or streaming as a workaround. Existing storage consumption and remaining monthly/lifetime quotas for this project are NOT VERIFIED. [Sandbox limits](https://docs.cloud.google.com/bigquery/docs/sandbox).

Distinguish three mechanisms:

- Anonymous query-result tables are normal SELECT results, creator-restricted, in the queried location, lasting up to 24 hours. They are not a reproducible cross-module staging contract. Cache remains disabled; do not rely on cached outputs as free reusable storage.
- Explicit CREATE TEMP TABLE is supported generally in scripts/sessions, with temporary storage accounting and up-to-24-hour post-script lifetime. Sandbox documentation does not list a blanket ban on all DDL or scripts, and script documentation explicitly mentions Sandbox for limited free execution. This does **not** certify account-specific success or every script feature. Crucially, dry runs of CREATE TEMP TABLE are unsupported and script dry runs can stop at the first DDL, so one successful script preview cannot validate all child statements/costs. Current SELECT-only infrastructure rejects this path. [Multi-statement queries and dry-run limitations](https://docs.cloud.google.com/bigquery/docs/multi-statement-queries).
- Named destination tables can receive single-SELECT query results with job configuration (create/write dispositions); this is distinct from SQL DML. Documented create/append/overwrite support makes expiring destination shards the more inspectable staging candidate. The docs are not a guarantee of current Sandbox policy/IAM/quota. A separate capability review is required; no trial write has occurred. Destination and source must share location **US**. [Destination tables, locations and permissions](https://docs.cloud.google.com/bigquery/docs/writing-results).

Required least-privilege permissions: jobs.create in execution project; source tables.getData; tables.create and tables.updateData in a private destination dataset; datasets.create only if no suitable private US dataset exists; table metadata/expiration management and tables.delete for controlled cleanup as applicable. Existing SELECT success does not prove any destination permission. Check existing dataset access inheritance and organization policies; do not grant broad project roles or disable policies automatically. No IAM/API audit was performed in this review.

**Proposed future load strategy:** one immutable destination shard per disjoint suffix range, each written by a separately preflighted single SELECT with all original parameter validation. Prefer write-if-empty and an explicit source-range manifest to avoid duplicated append after uncertain failures. Date-range partitioning of the *source reads* is legitimate; replacing the required full-history diagnostics with per-month results is not. Chunk sizes cannot be certified from the full-period average; future per-chunk Dry Runs and runtime cap remain necessary. Include original reported event_date and invalid-date state, exact user ID privately, event family/name, raw typed parameter values or sufficient lossless validity state, normalized IDs and event multiplicity. Technical-invalid records must remain accounted for. A weighted compression by all analytically relevant attributes may preserve repeated emissions exactly; ordinary deduplication may not.

Then use UNION ALL of nonoverlapping shards to compute full-history exact distincts and both FD directions before producing aggregates. Preserve raw/normalized mappings and exact monthly counterpart sets, including previous-observed versus previous-calendar month. Do not sum monthly distinct users/boards/pairs. A final SELECT over staging may itself exceed 1 GiB: staging is not inherently a solution to the cap. A potential further design routes every actual user and their entire history to one deterministic private bucket, retains original IDs for equality, then merges exact per-user statistics. Global distinct identifier/counterpart sets must still be unioned by actual values before cardinality/FD computation; temporal comparisons require complete monthly sets. Distinct-user totals may be added only over proven disjoint user buckets for the same output grain; distinct-user counts across histogram bins or determinants can overlap and need exact reconciliation. Bucketing hashes are routing only, never identity or exported IDs. Every extraction, bucket query and final merge needs an independent measured cost gate; none exists yet.

**Storage/cost envelope, not a measurement:** let N=5,697,343 selected events and s be actual average logical staged row size, including raw slots/validity metadata and string lengths. S=N*s, plus any duplicate staging layouts. Illustrative s=128/256/512/1024 bytes implies S=0.679176/1.358352/2.716705/5.433410 GiB respectively. Existing aggregates cannot establish s or an upper bound: board/class lengths, invalid raw payloads and private state cardinality are unknown. These scenarios do not prove remaining Sandbox storage suffices or final reads fit the cap. Measure only after separate authorization; lifetime quota is not restored by cleanup.

Let E be total source extraction bytes and R_i every staged read. Cumulative query processing is E+sum(R_i), plus independently necessary validation source reads and query billing rounding/minima. A full-projection single pass over disjoint source dates is approximately the original 1,142,201,168 bytes as an unverified planning scenario, not the estimate of any concrete chunk plan; downstream totals remain unknown. Published US on-demand reference is $6.25/TiB beyond the free allowance, and active logical storage $0.000031507/GiB-hour (about $0.023/GiB for 730 hours). Thus reference cost is 6.25*(billable bytes/2^40) plus 0.000031507*S*hours, subject to the selected storage model, free allowances and account rules. For illustration, 1 GiB read is approximately $0.00610 before free allowances/rounding, and 1 GiB held 24 hours about $0.000756. These are comparison prices, **not charges enabled for the current no-billing Sandbox**; exceeding Sandbox eligibility/quota is a blocker, not permission to spend. [Published pricing](https://cloud.google.com/bigquery/pricing).

Private dataset only; no public/shared dataset, raw/hashed user export, client-side user-history download or user-containing logs. Use a short explicit expiration (e.g. 24 hours if accepted), minimal IAM, run/table manifest and aggregate-only final delivery. Expiry is a backstop, not immediate cleanup; delete approved staging resources after validation, verify cleanup with permitted metadata operations, retain only non-sensitive receipts. Account for failure/retry orphan shards and the nonrefunded lifetime storage budget before starting.

**Infrastructure implications:** src/floodit_bigquery.py currently supports only a preflighted single SELECT with no destination/session configuration. Named destinations need a separately reviewed write-capable path with an allowlisted project/dataset, write-if-empty disposition, US, explicit authorization, unchanged <=1 GiB preflight/runtime limit, cache disabled, durable intent/job/destination receipts, non-export of private rows and cleanup handling. Scripts require a different multi-statement validation model. Neither extension, cloud resource, permission nor dependency was changed here. allow_execution=True alone must not be used to bypass these missing controls.

### Decision and most justified next step

**Full exact pipeline remains BLOCKED / NOT VERIFIED at 1 GiB.** Gated B/C have plausible under-cap projections; unconditional exact D does not. Suffix substitution neither has current-snapshot proof nor closes the byte gap. Private staging is a conditional architecture, not a Sandbox-certified or cost-certified solution.

Recommended next step, requiring a separate authorization: first settle a common-source/version strategy, then prepare an A-only execution/validation plan to test the slot invariants, technically-valid set equalities and raw/normalized forward mappings required for lossless D factorization. A is already measured below cap and can falsify the read-only route before introducing private storage. Do not claim A alone completes Step2B, and do not execute narrow B/C/D on historical zeros. If the necessary factorization gates fail, the next design choice is private expiring destination shards, preceded by a read-only account/IAM/quota review and an explicitly authorized infrastructure/staging proposal; there is no approved fallback execution today.

Offline acceptance checks for any future implementation: retain duplicate-key, all-null, conflicting-slot and mixed-type counterexamples; explicitly test gate rejection (including a violation introduced between reads), raw-vs-normalized collisions, missing joint population, many-to-one reverse mappings, cross-family differences, temporal gaps, empty denominators and exact weighted event mass. Compare all 13 keyed JSON row types against the original on synthetic fixtures, including NULL versus absent fields and shared A/D ownership. Existing synthetic results above remain historical; no new query implementation or new test-pass claim is introduced by this review.

F01–F57 unchanged; no empirical identifier finding added. Updated only this preparation note and progress during this review. No new BigQuery jobs of any kind, staging/result CSV/Step2C/Power BI/git add/commit/push. Stop awaiting review.

## SQL28A Gate Validation Preparation (2026-12-08)

**Readiness:** unchanged SQL28A is prepared for a separately authorized, independently preflighted **A-only observational execution**. It is not executed. It can establish the following predicates on its own observed population; transferring them to later jobs remains NOT VERIFIED without an enforceable common source version. Full exact pipeline remains BLOCKED / NOT VERIFIED. No SQL, original contract or population was reduced.

### Source-version verification strategy

| Mechanism | Available evidence / applicability | Strength and limitation |
| --- | --- | --- |
| REST tables.list, paginated | Enumerate the complete events_* manifest; select exactly the114 expected YYYYMMDD suffixes,20180612–20181003; inspect other wildcard-matching table types/schemas too | metadata API, not SELECT/Dry Run; a list response/page ETag is not a dataset-wide data snapshot |
| REST tables.get, STORAGE_STATS/FULL | Per table: tableReference,id,type,creationTime,etag,lastModifiedTime,schema,location,numRows,numBytes,streamingBuffer; dataset metadata can expose maxTimeTravelHours | no data rows retrieved; requires tables.get (plus tables.list for enumeration; datasets.get for dataset configuration). Current permissions and values NOT VERIFIED; no API calls made here |
| ETag comparison / conditional GET | Detect resource representation changes; compare all selected tables before/after A and each consumer | resource hash/cache validator, not a row-content checksum or a query-time version token; metadata-only edits may invalidate it; equality is only indirect evidence |
| lastModifiedTime, creationTime, schema and counts | Detect modifications/recreation/schema drift and obvious mass changes; numRows/numBytes exclude streaming-buffer data | no guarantee that equal totals mean equal rows; no assumed timely/atomic publication of all metadata; old table names do not prove immutability |
| INFORMATION_SCHEMA TABLE_STORAGE | storage_last_modified_time is a useful diagnostic | this is an additional SELECT job, outside this preparation; not silently substituted for REST metadata |
| Single SELECT A | one internally coherent query observation; its own technical counts and relations share the source expression | does not freeze a later B/C/D read or identify a reusable version in the current runner receipt |
| FOR SYSTEM_TIME AS OF | documented point-in-time reads on native BigQuery tables within dataset retention (2–7days), explicit UTC read point | can align multiple jobs if every actual source table is read at the same supported point; current wildcard A does not contain such a clause and is NOT pinned |
| Existing immutable snapshot tables | would provide an explicit stable table/version manifest | none verified; creating snapshots/staging is a write and not authorized here |

References: [tables.get metadata views](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables/get), [tables.list](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables/list), [Table resource semantics](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/tables), [ETag conditional requests](https://docs.cloud.google.com/bigquery/docs/paging-results), [time-travel retention](https://docs.cloud.google.com/bigquery/docs/time-travel).

**Wildcard applicability:** the reviewed wildcard documentation does not establish a supported reusable historical-version pin for this exact events_* query. Do not equate constant _TABLE_SUFFIX pruning with FOR SYSTEM_TIME; suffix selects event tables, not their versions. Do not claim a tested blanket incompatibility either: no syntax probe was submitted. The documented native-table approach is an explicit frozen list of physical tables, each read with the same constant UTC AS OF timestamp, combined with UNION ALL (no deduplication). This would require verifying native table types, table existence/schema at that read point, current retention, time-travel permissions/policies and successful future preflight. It is a separate SQL source redesign; unchanged SQL28A is not certified for it. Avoid per-job CURRENT_TIMESTAMP() offsets, which select different versions. Historical 2018 event dates do not allow time travel back to2018 now. [Query syntax](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax), [wildcard rules](https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables).

**A-only execution procedure proposed for separate authorization:** preserve SQL hash and existing receipt; obtain bounded read-only metadata manifests before/after A (if metadata permission is unavailable, record NOT VERIFIED); record UTC retrieval and job times, every table reference and schema hash; compare manifests fail-closed on drift. Run unchanged A only after the existing US/cache-disabled <=1GiB mandatory preflight, then preserve its aggregate result/receipt/checksum under a separately agreed output path. No result CSV is created in this preparation. Enforce all baseline/schema/quality/conservation checks below. Equal manifests label the run “no metadata drift observed”, not “source immutability proven”. Even successful A gates remain tied to that read; metadata stability alone does not authorize narrow B/C/D. Establish common pinning/immutable-source evidence first, or repeat the gates on the ultimately selected consistent source. No source owner guarantee has been obtained.

Metadata collection is a future execution-plan step, not a new infrastructure implementation. Store no ADC/token or event/user data in manifests. Existing execution receipts lack source versions; supplement with a local provenance receipt rather than changing runner code. TableMetadataView BASIC omits storage statistics; use STORAGE_STATS/FULL for this plan. No live REST metadata, INFORMATION_SCHEMA, time-travel trial or dataset setting change occurred here.

### Exact A output gate registry design

All paths below refer to decoded metrics_json; outer keys are the original12 NULL-aware output keys. Apply gates independently to each required event scope and family pool; all_period is primary, five months are diagnostics/reconciliation. Never add family rows to event rows or add raw and normalized rows. Board rows outside Quickplay are NOT APPLICABLE, not zero. Missing required rows/fields/unknown types are NOT VERIFIED (or schema FAIL when a required contract row is demonstrably missing); zero-denominator empirical assertions are NOT APPLICABLE. At preparation time every empirical predicate is **NOT VERIFIED**, regardless of synthetic PASS.

Let T=coverage.counts.total_events, B=board_valid_events, I=screen_id_valid_events, C=screen_class_valid_events, BI=board_screen_joint_valid_events, IC=screen_class_joint_valid_events and BIC=triple_joint_valid_events. These are counts of source events, not parameter occurrences. Ratios use the named denominator; compare integer counts for decisions.

| Gate / condition | Exact output fields | Denominator / unit | PASS / FAIL / NOT VERIFIED rule |
| --- | --- | --- | --- |
| G00 source mass and contexts | coverage.counts.total_events; presence.event_count | events per context | reconcile event all_period totals with CSV05:5,697,343 selected, Normal232,218,Quickplay1,353,499,unknown4,111,626; exact34-event/3-family×6period coverage contexts; unexpected difference FAIL, missing/unread evidence NOT VERIFIED; no sum of overlapping scopes |
| G01 board/class storage invariants | parameter_quality.non_null_string_count, non_null_int_count, non_null_float_count, non_null_double_count, unexpected_type_records, multiple_type_value_count | parameter_record_count plus source_events_with_key; board6Quickplay, class34labels | zero numeric slots/unexpected types/conflicting slots on ALL parameter records PASS; any nonzero FAIL for the simple STRING-only gate; missing counters NOT VERIFIED |
| G02 screen storage invariant | parameter_quality.non_null_string_count, unexpected_type_records, multiple_type_value_count; non_null_int/float/double_count | parameter_record_count; all34labels | omitted STRING slot count=0 PASS for numeric-only projection; positive FAIL; numeric conflicts separately retained/excluded by consumer, never COALESCE-corrected |
| G03 duplicate keys / null records | parameter_quality.source_events_with_repeated_key, all_null_value_count, multiple_type_value_count, parameter_record_count, source_events_with_key, technically_valid_events | duplicate events/key-bearing events; null/conflicting parameter records/parameter_record_count | zero anomalies PASS as clean-quality assertion; positives FAIL that assertion, not automatic lossless-population rejection if technical exclusions remain identical; duplicates must still be counted/excluded in future B/C; missing evidence NOT VERIFIED |
| G04 blank names and numeric validity | parameter_quality.empty_string_records, whitespace_only_records, trim_would_change_records, lower_would_change_records; numeric_quality.numeric_value_count, nan_count,infinity_count,fractional_count,unsafe_float_range_count,exact_int_min/max | relevant parameter records or numeric slot values, never events unless explicitly a coverage count | blanks/fractional/nonfinite/unsafe FLOAT excluded by existing eligibility; report counts without modifying strings; zero/negative IDs retained. Nonzero trim/lower diagnostics are not FAIL. Invalid numeric counters are not permission to normalize malformed values |
| G05 exact joint-valid populations | coverage.counts.B,I,C,BI,IC,BIC using full field names above; key/non-null counterparts separately | T for coverage; I/B/C for selection | 0<=BI<=min(B,I),0<=IC<=min(I,C),0<=BIC<=min(B,I,C) PASS conservation; violations FAIL. Joint KEY/non-null counts cannot substitute technically-valid counts |
| G06 class event-set equality | counts.screen_id_valid_events,screen_class_valid_events,screen_class_joint_valid_events | I and C; mismatches I−IC and C−IC events | I=C=IC>0 PASS for conservative lookup. Set inclusion follows from original predicate, so equal counts prove equality on A's observed source. Any unequal count FAIL; all zero NOT APPLICABLE; no assumption from global FD |
| G07 board event-set equality | counts.board_valid_events,screen_id_valid_events,board_screen_joint_valid_events; triple_joint_valid_events | B and I; B−BI,I−BI events | Quickplay B=I=BI>0 PASS, together with G06 implies BIC=I; verify explicitly. Unequal FAIL; all zero NOT APPLICABLE. Non-Quickplay N/A |
| G08 screen ID→board global FD | global_dependency entity_kind=board_screen,direction=right_to_left: counterpart_count,event_count,entity_key; relation_pair: counterpart_key(ID),entity_key(board),lefts_per_right | distinct screen determinants on BI; affected event mass/BI | every observed determinant counterpart_count=1 and reconstructed pair-degree lefts_per_right=1 PASS; >1 FAIL; empty joint is NOT APPLICABLE. Test both representations, full-period family pool AND event scopes |
| G09 screen ID→class global FD | global_dependency entity_kind=screen_class,direction=left_to_right; relation_pair.entity_key(ID),counterpart_key(class),rights_per_left | distinct screen determinants on IC; affected events/IC | same degree rule, both representations/full-history contexts. Reverse many-to-one may be valid forward mapping; retain exact reverse diagnostics |
| G10 mapping mass | relation_summary.joint_valid_events,distinct_pairs,distinct_left/right,ambiguous_left/right,events_affected_left/right/either; relation_pair.event_count,reported_dates | BI or IC within ONE context/representation | sum pair event_count=joint count; recomputed degrees/cardinalities/affected mass match summary and dependency rows PASS; mismatch FAIL; missing empty relation rows handled only after coverage proves zero |
| G11 raw↔normalized bridge | relation_pair ID key typed raw JSON vs normalized STRING; pair.event_count | joint-valid events BI/IC per context | parse raw INT64 exactly (JSON number or string); validate tag/slots/safe integer; normalize and group weighted raw pairs by actual normalized ID+counterpart. Exact equality with normalized pair mass PASS; differing pairs/mass FAIL; no result NOT VERIFIED. Typed raw cardinality may exceed normalized cardinality without error |
| G12 harmful normalization collision | G11 bridge + normalized G08/G09 | raw ID variants per normalized ID and normalized determinants | multiple typed IDs collapsing to one normalized ID with SAME counterpart can PASS; different counterparts FAIL the normalized functional lookup. Never infer normalized FD from raw FD. Do not sum raw distinct reported_dates after collapse |
| G13 monthly/calendar completeness | coverage.counts.invalid_date_events; monthly totals; relation_pair.reported_dates; global_temporal.previous_observed_month,added_counterparts,removed_counterparts,observed_set_changed,unobserved_month_gap | all_period events; monthly joint-valid event mass | monthly T+invalid_date_events=all_period T. All-period joint mass−monthly joint mass records joint-valid invalid-date events; retain all-period lookup. Monthly exact pair sets reproduce temporal fields; first observation not a stable comparison. A lacks suffix mismatch count; current suffix equivalence NOT VERIFIED and not required for this retained-event_date plan |
| G14 unique lookup and safe JOIN | pair-derived private local lookup keyed by family,representation,screen ID (and relation); duplicate-key check; weighted pair reconciliation | lookup determinant keys and eligible event mass | exactly one lookup row per key and complete coverage of eligible numeric IDs PASS at A snapshot. Duplicate keys even with identical payloads FAIL uniqueness; missing counterpart FAIL. Future D needs its own pre/post JOIN mass and unmatched checks; A does not measure a future JOIN |
| G15 common-source transfer | source manifest/pinning receipts outside SQL output | all114 source tables plus all gate/consumer jobs | demonstrably same supported pinned read/immutable source required for PASS; metadata drift FAIL; metadata equality alone NOT VERIFIED. A output cannot supply this proof |

G04 is a technical-eligibility/reconciliation gate rather than a blanket “all values must be valid” rule. Exact consumers retain these exclusions. Clean G03 is informative; it is not required for B/C if duplicate keys are handled identically. G01/G02 global omitted-slot invariants are required for narrow projections. Coverage fractions return NULL for T=0; they are not zero conversion/identity findings.

### Contract sufficiency and minimal additions

**Existing A is sufficient to evaluate conservative slot, population and mapping gates on A's observed population.** It contains the all-record parameter-quality branch, exact individual/joint technical counts and weighted raw/normalized pair maps; no new SQL columns are necessary for the strong all-or-nothing lookup route. The raw→normalized link can be derived losslessly from the typed raw JSON, then checked against the independently emitted normalized relation pairs. ID→board direction must be reversed explicitly. A has eight complete/fragment row types, not all13 final types; its five shared A/D fragments still lack the documented user fields. No empirical user-level result is supplied or inferred.

**Existing A is insufficient to certify source transfer or a future transformed D implementation.** Minimal additions are external provenance manifests/receipts and an offline gate registry/lookup uniqueness check, plus future consumer pre/post JOIN/unmatched/user-counter validation. These are not empirical findings and do not require changing A's output contract. Source pinning would change A's source SQL and therefore require a new mandatory Dry Run; no such variant is prepared or authorized for execution here.

If strong G06/G07 fails, the current sufficient proof is rejected; it does not prove that every possible exact redesign is impossible. A minimal optional future additive row type, **proposal only**, is `lookup_eligibility`: same context/representation keys plus screen key (explicit NULL bucket for invalid/missing IDs), counts of ID-valid, ID+board-valid, ID+class-valid, triple-valid and counterpart-only-with-invalid-ID events. This would test eligibility masks that are constant per lookup key and preserve mismatch mass. Mixed masks within the same available numeric key/context cannot be recovered exactly merely by adding global FD rows; additional retained discriminators or private consistent state may be needed. More granular event/month lookup may also be researched, but must preserve original pooled/full-history diagnostics and invalid-date cases. No proposed row type replaces original rows; SQL28A remains unchanged.

### Decision matrix after future A validation

| Decision | Required evidence | Meaning / next action |
| --- | --- | --- |
| A results sufficient for conditional B/C | reconciled A, G01 for B / G02 for C, identical retained technical exclusions; G15 also PASS before cross-job use | enough aggregate evidence for narrower projection eligibility; narrower SQL still needs separate preparation/preflight/authorization |
| A results sufficient for lossless D at its snapshot | G05–G14 PASS on required nonempty relations/representations/scopes, with G06/G07 independently checked | sufficient conservative event-level factorization predicates at A read; global FD alone insufficient; G15 and exact D implementation validation still required before use |
| additional evidence required | no results, schema/context gaps, unknown source version, empty relevant population, missing lookup/bridge/mass evidence | NOT VERIFIED / NOT APPLICABLE; no zero-filled pass or narrower execution |
| lossless D rejected | demonstrated population mismatch, conflicting normalized mapping, incomplete/nonunique lookup, failed join mass, or source drift | reject THIS lookup design/source transfer; preserve evidence; do not silently restrict source population |
| private staging required | full exact scope retained, lookup/read-only alternatives shown inadequate and no other verified under-cap read-only path | staging becomes a proposed architectural prerequisite, NOT an action authorized by a FAIL; first review private US storage/IAM/quota/source consistency and new write safety path. No current evidence establishes this branch as mandatory |

All empirical outcomes currently NOT VERIFIED. A-only remains partial diagnostics; no attempts/session identity/transitions/conversions are inferred.

### Offline validation plan and synthetic evidence

Created [pure offline gate primitives](../scripts/validate_phase2_board_screen_gates.py) and [synthetic regression tests](../tests/test_phase2_board_screen_gates.py). They perform no network/CSV IO and are **not a complete future CSV28A schema/registry validator**. Each primitive returns expected,actual,status,source, retaining actual evidence. Composite pair keys use structured tuples locally; any future JSON registry must use the existing lossless serialization pattern, never joined/stringified dictionary keys or skipkeys.

Twenty new test functions cover: one-to-one; many-to-one forward PASS/reverse FAIL; conflicting/missing counterparts; empty population N/A; global FD PASS with population mismatch FAIL; exact subset-count equality; invalid/missing counts; storage-gate violations; benign typed-ID collapse; harmful normalized collision despite raw FD PASS; weighted bridge loss; exact INT64 max; fractional/unsafe/nonfinite/conflicting slots; duplicate lookup JOIN multiplication; preservation of repeated emissions; many-to-one grouping across users/months; family-key separation; equal metadata NOT VERIFIED; changed ETag/lastModifiedTime/new-table FAIL; unchanged A receipt fingerprint.

Executed `.venv/bin/python -m pytest -q tests/test_phase2_board_screen_gates.py tests/test_phase2_board_screen_identity.py tests/test_phase2_board_screen_redesign.py tests/test_floodit_bigquery.py`: **84 PASS,20 subtests PASS** (20 new functions +64 existing tests). These are synthetic/local safety results, not BigQuery equivalence proofs. No proposed narrow B/C/D implementation was run.

Future full offline validation order: verify CSV checksum/schema/unique NULL-aware keys and manifest; reconcile34 event baselines/coverage categories/parameter-record conservation with CSV05/13 and documented numeric semantics (CSV14 is not a screen-ID audit); validate technical/missingness counts before FD; independently reconstruct both relation directions and raw→normalized weighted pair bridge; derive complete nonduplicated lookup; reconcile all-period/month/invalid-date mass and temporal sets; write every gate/context record with expected/actual/status/source. Reconcile any source differences explicitly rather than forcing historical baselines. Only then decide the conditional path; future D must additionally validate all five deferred user payloads and the full13-row-type contract.

### Existing Dry Run receipt and final execution readiness

Recomputed SQL28A SHA256 = `77c8fcb1bc444b53777e1a4675cf991ad42090850b1608642f9fcfbdd1c94767`, identical to the existing module receipt. SQL unchanged, so no new mandatory Dry Run was triggered in this preparation. Previously measured **948,401,168 bytes =0.883267417550087GiB**, below1,073,741,824 by125,340,656 bytes. Historical preflight used unchanged infrastructure,US,cache disabled. This estimate is historical; a future authorized execution must still use the runner's fresh mandatory preflight and cap, and stop if it fails.

```json
{"timestamp_utc":"2026-12-08","request_id":"REDACTED_EXECUTION_ID","sql_file":"28a_board_screen_identity.sql","estimated_bytes":948401168,"actual_bytes_processed":null,"actual_bytes_billed":null,"job_id":null,"status":"dry_run_succeeded"}
```

Receipt checked against `PUBLIC_LOCAL_ARTIFACTS/sql28_redesign_module_costs.json` hash and `PUBLIC_LOCAL_ARTIFACTS/sql28_redesign_dry_runs.jsonl`; original receipt above retained durably. No real job ID or processed/billed execution measurement exists for A. New SELECT0,DryRun0,metadata API0,staging0,result CSV0,additional processed bytes0. Changed during this preparation: this note,progress,new offline gate script,new tests only. Existing SQL/CSV/infrastructure/dependencies/Phase1 andF01–F57 preserved. No Step2C/PowerBI/git add/commit/push. Stop awaiting separate SQL28A execution authorization; no authorization inferred for B/C/D.


## SQL28A — Observational execution and full offline validation (2026-12-08)

**Current result:** A executed exactly once and fully validated. Conditional narrow B/C storage gates pass only for this observed source. Full exact pipeline remains BLOCKED / NOT VERIFIED. Conservative screen-ID→board lookup is rejected by observed ambiguities; source transfer/common snapshot, user-scoped properties and future exact architecture remain unverified. No B/C/D, staging or Step2C execution.

### Execution, export recovery and reproducibility

| Item | Observed result |
| --- | --- |
| SQL28A SHA256 | 77c8fcb1bc444b53777e1a4675cf991ad42090850b1608642f9fcfbdd1c94767 |
| Fresh mandatory Dry Run | 948401168 bytes / 0.883267417550087 GiB |
| Real SELECT / job ID | 1 / REDACTED_EXECUTION_ID |
| Processed / billed bytes | 948401168 / 948961280 |
| Location / cache / cap | US / disabled,cache_hit=false / 1,073,741,824 bytes |
| Job start / end UTC | 2026-12-08 15:14:39.466000+00:00 / 2026-12-08 15:18:32.990000+00:00 |
| Aggregate output rows | 57272473 |
| CSV size | 15077356851 bytes / 14.041882801 GiB |
| CSV SHA256 before = after | 36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250 |

[Execution receipt — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) retains the fresh preflight, single submission/success log, actual bytes, schema and export provenance. [CSV28A — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) contains **57,272,473 aggregate output rows**, not that many source events: scopes, representations, relation directions and row types deliberately repeat aggregate evidence. The source population remains **5,697,343 events**. The requested CSV is large (15,077,356,851 bytes); it has not been staged or committed to git.

The first local wrapper incorrectly expected STRING for reported_month; actual BigQuery type is DATE. SQL/job succeeded, but this assertion prevented export. The expectation and regression test were corrected. Existing job results were retrieved without query resubmission. Slow sequential download was interrupted and its incomplete CSV removed by existing export cleanup; the same completed result was then downloaded with nonoverlapping getQueryResults startIndex ranges. Every range had its exact requested record count; concatenated row count matches job receipt and all NULL-aware keys were independently checked. No new query job/SELECT/Dry Run was used for recovery. No temporary destination, load job, DDL, Storage API or source metadata scan was created.

### Complete validation registry

[Lossless registry — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence): **20,620 records**, each with expected,actual,status,source and technical/empirical classification. Technical: **17,617 PASS,0 FAIL**. Empirical: **2,462 PASS,256 FAIL,283 NOT APPLICABLE,2 NOT VERIFIED**. Counts are validation records, not independent source proofs. Strict sufficient-condition failures are preserved; no assertion, missing user field or failed invariant was replaced by zero.

The [reference CSV validator](../scripts/validate_phase2_board_screen_identity.py) and [bounded-memory full-file validator](../scripts/validate_phase2_board_screen_identity_large.py) apply the complete contract. Large-row predicates check exact violation counts over **all57,272,473 rows**; relation/dependency/temporal equality is reconstructed with exact local joins/sets. This is not sampling. Every schema/privacy/key/type predicate and all metadata context records are retained in the registry, rather than allocating a redundant PASS object per CSV row.

DuckDB2.0.1 was already installed; no dependencies were installed/changed. Its temporary local work database contains only the exported aggregate rows, not source events or user identifiers, and is not BigQuery staging. The in-memory reference and full-file paths were exercised with synthetic complete contracts/corruptions. **Pre-execution suite104 PASS,24 subtests; final suite111 PASS,24 subtests** after DATE regression, bounded-memory path and eligibility clarification. All new tests are in [CSV validator tests](../tests/test_phase2_board_screen_identity_validator.py) and [large-file validator tests](../tests/test_phase2_board_screen_identity_large.py); prior gate/safety suites retained.

Exact technical checks include ordered13-column schema (reported_month DATE,bucket INTEGER in job schema), JSON field sets/types, private/deferred user-field exclusion, duplicate NULL-aware12-column keys,222 coverage contexts, presence categories, CSV05 event totals, CSV13 slot/key/record/duplicate counters, event/parameter/slot mass, family/month reconciliation, raw→normalized weighted pair bridge, both FD directions/affected mass, and all temporal counterpart sets. Monthly distinct ID/user cardinalities were never summed. Reported DATE cardinalities are added only across disjoint calendar months. Existing CSV05/13 matched exactly; this does not prove cross-query row-level equivalence or source immutability.

| Row type | Rows |
| --- | --- |
| coverage | 222 |
| global_dependency | 22905084 |
| global_temporal | 11456658 |
| numeric_quality | 285 |
| parameter_quality | 478 |
| presence | 1392 |
| relation_pair | 22907844 |
| relation_summary | 510 |

### Storage quality and numeric eligibility

All target parameter records have zero duplicate keys,all-null records,conflicting slots and unexpected storage types. board/class STRING values are nonblank with zero trim-changing records. Board values are preserved as emitted; all1,353,499 would change under lowercasing. Class lowercasing would change30,697 Normal,427,186 Quickplay,1,622,236 mode-unknown records; this is a diagnostic, not normalization or an error. Board evidence is limited to the six Quickplay labels; class/ID evidence uses the34-label population and separate families.

| Family | Parameter | Key/non-null records | STRING | INT64 | FLOAT | DOUBLE | Technically valid |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mode_unknown | firebase_screen_class | 4084376 | 4084376 | 0 | 0 | 0 | 4084376 |
| mode_unknown | firebase_screen_id | 4084376 | 0 | 3847846 | 0 | 236530 | 3848264 |
| normal | firebase_screen_class | 216568 | 216568 | 0 | 0 | 0 | 216568 |
| normal | firebase_screen_id | 216568 | 0 | 69951 | 0 | 146617 | 70355 |
| quickplay | board | 1353499 | 1353499 | 0 | 0 | 0 | 1353499 |
| quickplay | firebase_screen_class | 1268932 | 1268932 | 0 | 0 | 0 | 1268932 |
| quickplay | firebase_screen_id | 1268932 | 0 | 1268932 | 0 | 0 | 1268932 |

| Family | Numeric slot | Values | Negative | Zero | Fractional | NaN/Inf | Outside safe FLOAT range |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mode_unknown | DOUBLE | 236530 | 119929 | 0 | 0 | 0/0 | 236112 |
| mode_unknown | INT64 | 3847846 | 1944384 | 0 | 0 | 0/0 | 0 |
| normal | DOUBLE | 146617 | 74240 | 0 | 0 | 0/0 | 146213 |
| normal | INT64 | 69951 | 34499 | 0 | 0 | 0/0 | 0 |
| quickplay | INT64 | 1268932 | 650371 | 0 | 0 | 0/0 | 0 |

All numeric slots are finite and integral, but **382,325 of383,147 DOUBLE records exceed abs(value)<=2^53−1**, so they fail the existing conservative exact-normalization rule. This is not a claim that Firebase source IDs are intrinsically corrupt.822 DOUBLE records are technically eligible (Normal404;mode-unknown418). All5,186,729 INT64 records remain eligible over their full signed range, including negative values; negative is not an exclusion and zero was not observed. INT64 exact extrema remain strings/integers in registry; FLOAT64 min/max are descriptive only. No FLOAT slots observed; required validation remains specified for future consumers.

### Joint coverage and selection

Key and non-null counts coincide here, but **joint key coverage is not joint technically-valid coverage**. ID and class keys co-occur on the same records, demonstrated by joint counts, not inferred from equal marginals. Class-valid=class key; ID-valid excludes382,325 unsafe DOUBLE records. Every ID-valid event has a valid class (IC=I); Quickplay every ID-valid event also has valid board (BI=BIC=I).

| Family | Events T | ID/class key = joint key | ID-valid = IC | Key/T | IC/T | Class-valid without valid ID | Missing ID key |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mode_unknown | 4111626 | 4084376 | 3848264 | 99.337245% | 93.594700% | 236112 | 27250 |
| normal | 232218 | 216568 | 70355 | 93.260643% | 30.296962% | 146213 | 15650 |
| quickplay | 1353499 | 1268932 | 1268932 | 93.751972% | 93.751972% | 0 | 84567 |

Quickplay board key/non-null/valid=1,353,499 (100%); board-ID joint key/non-null/valid=1,268,932;84,567 board-valid records lack ID and class keys. Their board-value distribution/cardinality is **NOT VERIFIED** from A outputs. In Normal,146,213 class-valid rows fail ID eligibility; mode-unknown236,112. Missing-key counts are15,650 Normal,84,567 Quickplay,27,250 mode-unknown. Overall ID key/non-null=5,569,876,ID-valid/joint-class-valid=5,187,551;127,467 lack keys. These mutually exclusive exclusions reconcile to T. Conditional selection varies greatly by family/storage; no MAR, platform-causal interpretation or generalization to excluded records is established.

Full event-specific coverage (BI N/A outside Quickplay):

| Family | Event | T | ID/class key | ID-valid = IC | Board-valid | BI |
| --- | --- | --- | --- | --- | --- | --- |
| mode_unknown | ad_reward | 1912 | 1901 | 1901 | N/A | N/A |
| mode_unknown | app_exception | 5156 | 4176 | 4176 | N/A | N/A |
| mode_unknown | app_update | 2473 | 2144 | 2144 | N/A | N/A |
| mode_unknown | challenge_a_friend | 524 | 355 | 355 | N/A | N/A |
| mode_unknown | challenge_accepted | 5 | 4 | 4 | N/A | N/A |
| mode_unknown | completed_5_levels | 1867 | 1848 | 45 | N/A | N/A |
| mode_unknown | dynamic_link_app_open | 19 | 18 | 18 | N/A | N/A |
| mode_unknown | dynamic_link_first_open | 16 | 16 | 16 | N/A | N/A |
| mode_unknown | error | 1714 | 1677 | 1677 | N/A | N/A |
| mode_unknown | firebase_campaign | 5411 | 4711 | 4711 | N/A | N/A |
| mode_unknown | first_open | 4322 | 581 | 581 | N/A | N/A |
| mode_unknown | in_app_purchase | 27 | 1 | 1 | N/A | N/A |
| mode_unknown | level_up | 35666 | 35284 | 3694 | N/A | N/A |
| mode_unknown | no_more_extra_steps | 2792 | 2771 | 2771 | N/A | N/A |
| mode_unknown | os_update | 3290 | 2249 | 2249 | N/A | N/A |
| mode_unknown | post_score | 242051 | 230825 | 30697 | N/A | N/A |
| mode_unknown | screen_view | 2247623 | 2247623 | 2247623 | N/A | N/A |
| mode_unknown | select_content | 105139 | 101749 | 101749 | N/A | N/A |
| mode_unknown | session_start | 74353 | 74082 | 74082 | N/A | N/A |
| mode_unknown | spend_virtual_currency | 9363 | 9291 | 9291 | N/A | N/A |
| mode_unknown | use_extra_steps | 8945 | 8874 | 6283 | N/A | N/A |
| mode_unknown | user_engagement | 1358958 | 1354196 | 1354196 | N/A | N/A |
| normal | level_complete | 33986 | 33500 | 1910 | N/A | N/A |
| normal | level_end | 54582 | 48166 | 13802 | N/A | N/A |
| normal | level_fail | 17353 | 10304 | 7529 | N/A | N/A |
| normal | level_reset | 8535 | 8492 | 1210 | N/A | N/A |
| normal | level_retry | 43345 | 42452 | 3669 | N/A | N/A |
| normal | level_start | 74417 | 73654 | 42235 | N/A | N/A |
| quickplay | level_complete_quickplay | 191088 | 187186 | 187186 | 191088 | 187186 |
| quickplay | level_end_quickplay | 349729 | 314684 | 314684 | 349729 | 314684 |
| quickplay | level_fail_quickplay | 137035 | 102866 | 102866 | 137035 | 102866 |
| quickplay | level_reset_quickplay | 122278 | 121392 | 121392 | 122278 | 121392 |
| quickplay | level_retry_quickplay | 29939 | 29045 | 29045 | 29939 | 29045 |
| quickplay | level_start_quickplay | 523430 | 513759 | 513759 | 523430 | 513759 |

### Exact pooled and event-specific mappings

“Global” here means across observed users within one declared event/family context; no all-family identity pool is introduced. No user scope/count is present in A. Mappings describe **joint-valid** records only.

| Family | Relation | Representation | Joint events | Pairs | Left values | Right values | Ambiguous left/right | Affected left/right events |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mode_unknown | screen_class | normalized | 3848264 | 1686754 | 1686754 | 56 | 0/52 | 0/3848257 |
| mode_unknown | screen_class | raw | 3848264 | 1686815 | 1686815 | 56 | 0/52 | 0/3848257 |
| normal | screen_class | normalized | 70355 | 17076 | 17076 | 11 | 0/9 | 0/70351 |
| normal | screen_class | raw | 70355 | 17086 | 17086 | 11 | 0/9 | 0/70351 |
| quickplay | board_screen | normalized | 1268932 | 298111 | 3 | 297508 | 3/529 | 1268932/13307 |
| quickplay | board_screen | raw | 1268932 | 298111 | 3 | 297508 | 3/529 | 1268932/13307 |
| quickplay | screen_class | normalized | 1268932 | 297508 | 297508 | 15 | 0/13 | 0/1268930 |
| quickplay | screen_class | raw | 1268932 | 297508 | 297508 | 15 | 0/13 | 0/1268930 |

screen_class orientation is ID→class; board_screen orientation is board→ID. Thus ID→class is functional on every observed event/family joint-valid subset, in both representations; ID→class is many-to-one; the reverse class→ID dependency is not functionally unique. Raw→normalized pair **event mass is exactly equal** after lossless normalization. Normal ID cardinality falls17,086→17,076 and mode-unknown1,686,815→1,686,754 as typed values collapse; no conflicting class mapping is created. Quickplay is INT64-only and cardinalities remain297,508.

On Quickplay joint-valid records, raw board labels are **S,M,L**,3 values; this is not a full-population board cardinality claim. They correspond to298,111 ID/board pairs. ID→board fails for529 of297,508 IDs (**0.177810%), affecting13,307 of1,268,932 joint-valid events (**1.048677%). All3 board determinants have many IDs. No attempted linkage or attempt/session semantics follow from these aggregates.

| Quickplay event | Joint pairs | Boards on joint subset | IDs | Ambiguous IDs | Affected events |
| --- | --- | --- | --- | --- | --- |
| level_complete_quickplay | 43140 | 3 | 43002 | 124 | 1075 |
| level_end_quickplay | 57082 | 3 | 56783 | 263 | 2967 |
| level_fail_quickplay | 24101 | 3 | 23955 | 129 | 1072 |
| level_reset_quickplay | 13694 | 3 | 13597 | 80 | 1296 |
| level_retry_quickplay | 28887 | 3 | 28887 | 0 | 0 |
| level_start_quickplay | 256821 | 3 | 256400 | 373 | 4110 |

ID→board conflicts remain within individual event/month contexts (e.g. level_start_quickplay has51/126/108/78/10 ambiguous IDs in June–October respectively). Event-specific retry has zero ambiguous IDs, but cannot certify the other five event populations. Therefore adding event/month to this lookup does not solve all required board relations.

### Temporal diagnostics

Reported dates are valid in all observed source records; all-period/month event and pair mass reconcile exactly. This does **not** establish current event_date=_TABLE_SUFFIX; no new suffix comparison was executed. June/October are partial calendar months. Previous-observed month and previous-calendar month remain distinct.

| Family | Relation / direction | Observed determinant-month rows | First | Comparisons | Changed sets | Gap flags | Added / removed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mode_unknown | screen_class / left_to_right | 1687275 | 1686754 | 521 | 0 | 2 | 0 / 0 |
| mode_unknown | screen_class / right_to_left | 244 | 56 | 188 | 188 | 5 | 1416362 / 1642918 |
| normal | screen_class / left_to_right | 17096 | 17076 | 20 | 0 | 0 | 0 / 0 |
| normal | screen_class / right_to_left | 40 | 11 | 29 | 29 | 0 | 11266 / 16757 |
| quickplay | board_screen / left_to_right | 15 | 3 | 12 | 12 | 0 | 235052 / 290675 |
| quickplay | board_screen / right_to_left | 297700 | 297508 | 192 | 3 | 0 | 2 / 2 |
| quickplay | screen_class / left_to_right | 297700 | 297508 | 192 | 0 | 0 | 0 / 0 |
| quickplay | screen_class / right_to_left | 55 | 15 | 40 | 40 | 1 | 234540 / 289984 |

ID→class changed sets=0 among20 Normal,192 Quickplay,521 mode-unknown comparisons. These are a small repeatedly observed subset of the full ID population; they do not prove global semantic identity, source immutability or unseen-month continuity. They are also consequences consistent with the observed full-period FD, not independent validation evidence. ID→board has3 changed sets among192 comparisons; board→ID has12/12 changes. Class→ID changes reflect observed counterpart populations. None demonstrates renaming, ordered transitions, sessions, attempts or conversion. Gap flags compare with the previous *observed* month and do not fill missing months.

### Gates, eligibility clarification and decision matrix

All original G06/G07 strict equalities remain in the registry, with their empirical FAILs. They are conservative **sufficient**, not necessary, conditions. A joint-only D relation can have ID-valid=joint-valid while counterpart-valid contains extra events: those extra events are outside the original joint relation and do not themselves invalidate ID-side reconstruction. Added G06-rel/G07-rel test this one-sided relation eligibility without deleting the strict results. They PASS for all nonempty observed contexts. This does not rescue board lookup: G08 fails, including event/month scopes. It does not certify G14 future JOIN/user metrics or G15 common-source transfer.

Empirical FAIL breakdown: G06 strict class-population72;G07 strict board-population42;G08 ID→board70;G04 clean numeric72. These are context/representation assertions, not256 unique data anomalies. Technical validation PASS is independent of these empirical failures. G14/G15 remain NOT VERIFIED; empty populations remain N/A, not zero-ambiguity evidence.

| Path | Observed evidence | Current decision / remaining requirement |
| --- | --- | --- |
| Conditional B,STRING-only board | G01 storage PASS; duplicates/conflicts/blank0; complete board coverage | Conditional source-local feasibility; needs common version,prepared narrow query and fresh cost gate. No B execution. |
| Conditional C,numeric-only ID | G02 omitted STRING count0; exact signed INT64/mixed DOUBLE rules retained | Conditional source-local feasibility; keep unsafe DOUBLE exclusion,do not drop negative IDs. Common version/query preflight missing. |
| Screen/class-only D factorization | I=IC; ID→class functional raw/normalized; benign typed collapse | Potential partial component only; future exact JOIN/user fields/source/cost validation required; not complete D. |
| Full numeric-only lossless D lookup | ID→board ambiguous529 IDs; conflicts also inside event/month | Rejected for the evaluated family/event/month lookup designs. Cannot pick arbitrary board or drop13,307 affected events. |
| Additional evidence | G14 future JOIN/user payloads,G15 common source; no B/C/D results | NOT VERIFIED. A cannot prove identifier uniqueness/reuse across users,boards per user,repeated starts per user-board or user-scoped FD. |
| Alternative architecture | Need exact board+ID+user association under1GiB,not recoverable from A marginals | Separate read-only redesign review or separately approved consistent private staging with IAM/quota/write controls. Neither proven feasible nor authorized here. |

Previously projected narrow B1,058,856,744 bytes and C961,804,378 bytes remain **unmeasured candidates**, not approved executable estimates. Original D1,142,201,168 remains over cap. No cap increase,scope reduction,approximation,monthly NDV summation or unsupported source equivalence has been introduced. Private staging is not automatically “required” merely by these lookup FAILs; alternative exact architectures still require review. No staging,DDL,INSERT,load or cloud resource change was performed.

### Findings and stop

F58 documents storage-dependent safe-screen eligibility; F59 documents conditional mapping/lookup limitations (see cumulative report). F01–F57 preserved verbatim. Existing SQL/CSV,Phase1,infrastructure and dependencies unchanged. User-dependent fields remain absent,never zero-filled. No B/C/D,Step2C,attempt reconstruction,PowerBI,git add/commit/push. Stop awaiting review; this authorization is exhausted by the single SQL28A SELECT.


## SQL28A — Output Cardinality & Artifact Scalability Audit (2026-12-08)

**Audit only.** No BigQuery client/jobs,Dry Runs or real SELECTs; no source/staging/infrastructure/dependency/Git-index changes. Exact local profiling uses the accepted CSV28A and existing DuckDB2.0.1. No full-file conversion or reporting CSV was produced. Original15,077,356,851-byte CSV and SHA256 remain unchanged. F01–F59 and G00–G15 evidence are preserved; no F60 is added. Only this preparation note and progress are updated in the repository.

### Exact cardinality profile and reconciliation

Single bounded-memory CSV scan grouped by the full seven requested dimensions, each one-dimensional marginal and total. **316 observed full combinations +43 marginal groups +1 total =360 profile records**. DuckDB memory limit768MB is a configured bound,not measured peak RSS. An in-memory DuckDB connection was used;actual peak RSS/internal spill footprint was not instrumented. No full local validation database or converted evidence copy was written. SHA256 before/after=`36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250`. Full combinations and every marginal reconcile independently to **57,272,473 output rows**. NULL is an actual SQL NULL grouping value,not a rolled-up total or missing direction inference; grouping flags distinguish those cases.

These are output-record counts,not event/user/attempt denominators. Source-event baseline is5,697,343. Output/source row ratio10.052488151 is descriptive expansion,not a conversion rate.


**row_type marginal**

| row_type | Exact rows | Share of output |
| --- | --- | --- |
| `relation_pair` | 22907844 | 39.998000% |
| `global_dependency` | 22905084 | 39.993181% |
| `global_temporal` | 11456658 | 20.003777% |
| `presence` | 1392 | 0.002430% |
| `relation_summary` | 510 | 0.000890% |
| `parameter_quality` | 478 | 0.000835% |
| `numeric_quality` | 285 | 0.000498% |
| `coverage` | 222 | 0.000388% |

**family marginal**

| family | Exact rows | Share of output |
| --- | --- | --- |
| `mode_unknown` | 42424324 | 74.074545% |
| `quickplay` | 14419812 | 25.177561% |
| `normal` | 428337 | 0.747893% |

**scope marginal**

| scope | Exact rows | Share of output |
| --- | --- | --- |
| `event` | 34273830 | 59.843461% |
| `family` | 22998643 | 40.156539% |

**period_kind marginal**

| period_kind | Exact rows | Share of output |
| --- | --- | --- |
| `month` | 34372556 | 60.015840% |
| `all_period` | 22899917 | 39.984160% |

**representation marginal**

| representation | Exact rows | Share of output |
| --- | --- | --- |
| `raw` | 28635258 | 49.998292% |
| `normalized` | 28634838 | 49.997558% |
| `not_applicable` | 2377 | 0.004150% |

**entity_kind marginal**

| entity_kind | Exact rows | Share of output |
| --- | --- | --- |
| `screen_class` | 50058422 | 87.403982% |
| `board_screen` | 7212730 | 12.593711% |
| `board_screen_class` | 336 | 0.000587% |
| `screen_id` | 285 | 0.000498% |
| `not_applicable` | 222 | 0.000388% |
| `firebase_screen_class` | 218 | 0.000381% |
| `firebase_screen_id` | 218 | 0.000381% |
| `board` | 42 | 0.000073% |

**direction marginal**

| direction | Exact rows | Share of output |
| --- | --- | --- |
| `left_to_right` | 30031554 | 52.436279% |
| `NULL` | 22909054 | 40.000113% |
| `right_to_left` | 4330188 | 7.560679% |
| `11` | 264 | 0.000461% |
| `00` | 264 | 0.000461% |
| `01` | 264 | 0.000461% |
| `10` | 264 | 0.000461% |
| `INT64` | 213 | 0.000372% |
| `DOUBLE` | 72 | 0.000126% |
| `001` | 42 | 0.000073% |
| `101` | 42 | 0.000073% |
| `011` | 42 | 0.000073% |
| `000` | 42 | 0.000073% |
| `100` | 42 | 0.000073% |
| `110` | 42 | 0.000073% |
| `010` | 42 | 0.000073% |
| `111` | 42 | 0.000073% |


The three high-cardinality types total57,269,586 rows (**99.994959%**): relation_pair22,907,844,global_dependency22,905,084,global_temporal11,456,658. Remaining2,887 rows are metadata/summary. Mode-unknown contributes42,424,324 rows (74.074545%); screen_class contributes50,058,422 (87.403982%). Family and relation marginals overlap and must not be added together.

The six largest full combinations are mode_unknown/event/month/screen_class, for relation_pair (NULL direction),global_dependency(left_to_right),global_temporal(left_to_right),each raw and normalized: **2,555,120 rows each**,15,330,720 total (26.768043% rounded from26.768042651%). Four analogous all_period pair/dependency combinations add2,554,066 each; top10 contribute25,546,984 rows (44.606043%). The full ranked table below provides every observed combination,not only the largest. Event names and individual month labels are intentionally pooled in this requested seven-dimensional profile; their original distinctions remain in the full NULL-aware row key.

### Intentional expansion versus accidental duplication

Accepted full-file validation recorded **zero duplicate NULL-aware12-column keys**. This audit reuses that check because the input checksum is identical; it did not repeat the expensive full-key grouping or assume marginal counts prove uniqueness. CSV row count also matches the completed job receipt.

Expansion is intentional: event and family scopes; all-period and observed calendar-month evidence; raw and normalized storage representations; two separate relations; pair,determinant and temporal grains. Global_temporal exists only for months,explaining why month rows exceed all_period rows. raw/normalized row counts differ by420,consistent with typed-value collapse and repeated contexts; they are not duplicate records to remove. Direction is overloaded by row type: left/right FD orientation,presence bit category,numeric storage tag,or NULL. It is not an event transition.

There is substantial **exactly derivable materialization redundancy**,distinct from duplicate keys: dependency/summary/temporal records repeat information reconstructable from pair facts. DISTINCT/deduplication of the exported rows is not a valid compaction method.

### Analytical contract: necessary versus exactly derivable evidence

| Evidence family | Unit / role | Retain or derive; exactness constraint |
| --- | --- | --- |
| coverage222 | source-event denominators,individual/joint key/non-null/valid counts,zero-context scaffold | Retain; eligible pair rows cannot recover excluded or missing-event populations. G00,G05–G07 and relation-eligibility gates. |
| presence1,392 | mutually exclusive key-presence categories | Retain small metadata; some two-key counts derive from coverage inclusion/exclusion,but triple categories and invalid/missing populations must not be inferred from eligible pairs. |
| parameter_quality478 | parameter occurrences versus source events,duplicates,null/conflicting slots,blank/type diagnostics | Retain; not derivable from valid-pair-only evidence. G01–G04; preserve all anomaly counters even where observed0. |
| numeric_quality285 | raw numeric-slot values,technical range/finite/integrality/extrema | Retain;382,325 excluded DOUBLE records are absent from pair facts. Exact INT64 extrema must not become float. G02/G04. |
| relation_pair22,907,844 | one exact pair per context/representation/relation;event_count,reported_dates,degrees | Canonical evidence; retain all contexts and both representations. Degrees derive exactly from pair-key sets; event_count/reported_dates remain stored. |
| relation_summary510 | joint mass,cardinalities,ambiguity and affected-event mass | Exactly derive from pair facts and their determinant degrees. Already independently reconstructed in accepted validation;G08–G12/reporting. |
| global_dependency22,905,084 | one determinant per direction/context/representation | Exactly derive degree=COUNT(DISTINCT actual counterpart),event_count=SUM(pair weights). Preserve both directions and keys;no approximations. |
| global_temporal11,456,658 | observed determinant-month per direction/representation | Exactly derive from complete monthly pair sets:previous observed month,exact added/removed sets,degree/mass,calendar gap and first-observation NULLs. G13. |
| future lookup/user reconciliation | original pair keys and deferred A/D field ownership | Retain ambiguous pairs,not arbitrary counterpart; A-only cannot derive distinct users,user-scoped FD or missing user-dependent payloads. G14/G15 remain NOT VERIFIED. |

**Non-interchangeability:** never sum monthly distinct IDs to obtain all-period cardinality; never sum event-scoped distinct dates into family distinct dates; never sum raw-variant distinct dates after normalized IDs collapse. Counts of dates do not encode the underlying day sets. Thus the safe canonical proposal retains original event/family,all_period/month and raw/normalized **pair records with reported_dates**. It does not derive all such records from a smaller monthly raw-only table. Coverage/key/parameter/numeric-slot units also remain distinct.

### Storage feasibility — measured samples, not a full conversion

Local free-space snapshots omitted from this public edition. These are separate platform readings,not a future reservation or guaranteed peak-workspace budget. Only bounded Parquet probes totaling327,378 bytes were written under /tmp and retained; no existing file was deleted/overwritten. gzip was measured in memory. pandas is installed but pyarrow/fastparquet are not; **native DuckDB Parquet COPY/read support was tested**,so no dependency installation was needed.

Sample:32 smallest DuckDB hash values of the full NULL-aware row key per seven-dimension combination,or all rows for smaller groups;6,008 records. This deterministic bounded sample overrepresents rare metadata and is **not a representative full-file compression estimator**. It includes all316 observed strata but not all identifier/content diversity. Exact gzip decompression and typed Parquet EXCEPT ALL/count round trips passed.

| Format / probe | Measured sample bytes | Sample ratio CSV/format | Naive full-file arithmetic,NOT VERIFIED |
| --- | --- | --- | --- |
| CSV in memory | 1949024 | 1.000000 | Original full CSV measured15,077,356,851 bytes |
| gzip CSV,level6,mtime0 | 117635 | 16.568402 | 910006687 bytes |
| Parquet ZSTD,DuckDB defaults,row-group2,048 | 119020 | 16.375601 | 920720839 bytes |
| Parquet SNAPPY,row-group2,048 | 208358 | 9.354208 | 1611826185 bytes |

The naive extrapolations above apply the sample ratio mechanically; they have no confidence interval,are not upper bounds,and cannot justify GitHub/LFS eligibility or a production storage budget. Full-file gzip/Parquet sizes and conversion peak RAM/disk/time are **NOT VERIFIED**. Codec settings,row-group size,ordering,dictionary limits and high-cardinality values change compression. Small Parquet footer/row-group overhead also differs from full conversion. Audit wall time77.61s includes hashing/profiling/probes and is not a full-conversion benchmark.

CSV remains the immutable byte-level evidence,stream-readable but repetitive/text-typed and expensive to parse repeatedly. gzip provides streaming lossless byte preservation but limited selective access and still requires CSV/JSON parsing. Typed Parquet offers column pruning,native DATE/INT64/NULL storage and dictionary/codec compression; metrics_json retained as STRING still needs JSON parsing. A future canonical typed layer can avoid large redundant JSON payloads,but its full measured size/roundtrip must precede any migration decision. Original CSV is not replaced/deleted by this proposal.

Measured Parquet samples remain `PUBLIC_LOCAL_ARTIFACTS/sql28a_audit_sample_zstd.parquet` and `PUBLIC_LOCAL_ARTIFACTS/sql28a_audit_sample_snappy.parquet`; the audit profile/probe receipt is `PUBLIC_LOCAL_ARTIFACTS/sql28a_output_audit.json`. No reporting CSV or full-format artifact was created.

### Privacy of high-cardinality evidence

The approved export contains no raw/hashed user_pseudo_id,individual histories or source event timestamps. Nevertheless,screen ID values and pair/determinant/month combinations are linkable pseudonymous activity attributes; aggregate-only rows may have weight1. They are not automatically anonymous or safe for public GitHub publication. Compression/Parquet does not anonymize them. Keep full high-cardinality evidence and probe files access-restricted; retain privacy review for identifier extrema and future user-dependent outputs. Proposed public-facing reporting should avoid per-ID keys; all required metrics remain in private evidence/validation layers. No upload or privacy transformation was performed here.

### Repository safety and proposed manifest

At audit time CSV28A is **untracked,not staged,not ignored**. git ls-files --stage returns no entry;git diff --cached --name-only is empty;git check-ignore finds no matching rule. Existing .gitignore covers virtualenv/cache,selected dashboard directories,.env patterns and notes/reviews; it does not exclude this CSV or general processed outputs. No .gitignore/.gitattributes/index edit was made. An unrestricted future git add could pick up this15GB file; this audit performed none.

Recommend keeping code,SQL,small receipts/registries,documentation and small exact reporting metadata in Git; keep immutable full evidence in an approved private artifact location with content-addressed/versioned storage. Before future commits,explicitly approve an exact-path ignore rule for CSV28A and future large artifact paths; do not blanket-ignore the previously versioned small CSV05/13 etc. No move,upload,deletion,Git LFS setup or history rewrite is performed/proposed as an automatic action.

GitHub blocks ordinary Git files above100MiB. LFS per-file limits are plan-dependent2GB/4GB/5GB; this15.077GB original exceeds every listed maximum. Full compressed sizes and account plan are unverified,so “just use LFS” is not a supported default. [GitHub ordinary-file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github),[Git LFS limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage).

**Manifest proposal only** (embedded here; no artifact migration or new manifest file):

```json
{
  "manifest_schema": "proposed.phase2.artifact.v1",
  "artifact_role": "immutable full SQL28A evidence",
  "path": "unavailable:28a_board_screen_identity.csv",
  "sha256": "36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250",
  "size_bytes": 15077356851,
  "row_count": 57272473,
  "sql_path": "sql/phase2/28a_board_screen_identity.sql",
  "sql_sha256": "77c8fcb1bc444b53777e1a4675cf991ad42090850b1608642f9fcfbdd1c94767",
  "execution_receipt": {
    "path": "unavailable:phase2_board_screen_identity_execution_receipt.json",
    "sha256": "e8fac00438c3d3c3fa1a8490f8a2cfeb60b0ddfadbbd8fe004b63c12022a1e06",
    "job_id": "REDACTED_EXECUTION_ID",
    "location": "US",
    "estimated_bytes": 948401168,
    "processed_bytes": 948401168,
    "billed_bytes": 948961280,
    "cache_hit": false
  },
  "validation_registry": {
    "path": "unavailable:phase2_board_screen_identity_validation_registry.json.gz",
    "sha256": "b711697f3e0b85cf365abeaa46667f5c6f980cf80c2f37303b31b94f7dffc344",
    "technical_status": "PASS",
    "common_source_transfer": "NOT VERIFIED"
  },
  "source": {
    "table_pattern": "firebase-public-project.analytics_153293282.events_*",
    "suffix_start": "20180612",
    "suffix_end": "20181003",
    "version_verification": "NOT VERIFIED"
  },
  "csv_format": {
    "encoding": "UTF-8",
    "delimiter": ",",
    "quote": "\"",
    "record_terminator": "CRLF",
    "null": "empty CSV field; see per-row-type contract"
  },
  "original_key": [
    "row_type",
    "family",
    "scope",
    "event_name",
    "period_kind",
    "reported_month",
    "representation",
    "entity_kind",
    "direction",
    "entity_key",
    "counterpart_key",
    "bucket"
  ],
  "artifact_storage": {
    "current": "local,untracked,not ignored",
    "future_private_uri": null,
    "publication_authorized": false
  },
  "derived_artifacts": [],
  "reproduction": {
    "duckdb_version": "2.0.1",
    "profile_dimensions": [
      "row_type",
      "family",
      "scope",
      "period_kind",
      "representation",
      "entity_kind",
      "direction"
    ],
    "profile_grouping_sets": "full seven-dimensional combinations + seven one-dimensional marginals + grand total",
    "profile_sample": "32 bottom-hash rows per full combination; nonuniform;6008 total"
  }
}
```

Future derived-artifact entries must name parent checksum,semantic schema/version,codec/row groups,physical paths/partitions,actual bytes/rows/SHA256,derivation SQL/code hash,tool versions and exact reconstruction validation receipt. Do not put credentials,signed URLs or private user identifiers in manifests. Matching aggregate counts/SHA of an output does not certify the source table's immutability; source-version status remains explicitly NOT VERIFIED.

### Proposed compact exact artifact architecture

| Layer | Grain / keys / fields | Exact derivation and checks |
| --- | --- | --- |
| L0 immutable full evidence | Original13-column CSV and12-column NULL-aware key;execution/validation receipts;original SHA | Keep unchanged. External storage is a proposal only. Byte-level provenance remains distinct from semantically reconstructed output. |
| L1 canonical metadata | 2,377 original coverage/presence/parameter_quality/numeric_quality rows;row_type+context+entity/direction fields and full payload | Retain all key/technical/anomaly/denominator/NULL information. Small metadata is not worth risky elimination. |
| L1 canonical pair facts | 22,907,844 rows;context_id,representation,relation,left_key,right_key,event_count,reported_dates;dictionary tables preserve exact context/key strings | Drop only physically repeated pair-degree fields in the proposal;recompute from complete sets. Preserve both representations/all scopes/all periods because distinct-date unions are not recoverable from counts alone. |
| L2 validation reconstruction | Same original dependency/summary/temporal keys and fields,decoded semantics | Regenerate22,905,084 dependencies,510 summaries,11,456,658 temporal rows exactly;NULL-aware joins/EXCEPT ALL,each field,all direction/context keys and counts must match. Existing full-file validation proves these derivations on current input. |
| L2 gate registry | gate/context/representation/relation/status with expected/actual/source lineage | Preserve all G00–G15,strict FAILs and separate G06-rel/G07-rel;do not turn N/A/NOT VERIFIED into PASS or missing D fields into0. |
| L3 compact exact reporting | 2,377 metadata+510 summary+176 existing temporal-summary records =3,063 heterogeneous logical records | Reporting view only;not a substitute for per-determinant evidence. Keep exact temporal first/comparison/change/gap/add/remove counts by declared scopes;no user conversion or cross-scope summation. |
| future lookup/user joins | lookup candidate key includes context,representation,relation and actual screen ID;future A/D merge uses full original NULL-aware key | Keep multiple counterparts with explicit degree and weights. No ANY_VALUE/first/approximate hash identity;no inference of user counters from A. Future schemas/owners/source-version proofs remain required. |

L1 would have **22,910,221 canonical records**,with34,362,252 derivative rows (59.997849% of original output rows) regenerated rather than redundantly stored. This is a **row-count design calculation**,not measured byte compression or an implemented conversion. No metric is removed: exact per-ID results remain reconstructable on demand. A typed/dictionary representation may reduce bytes further,but must retain exact raw typed JSON key strings or a proven reversible encoding; normalization or hashing must not silently change keys. Semantic reconstruction need not reproduce CSV byte ordering/JSON formatting; only L0 owns the original byte checksum.

All-period/event/family rows remain explicit unless a separately proven representation supplies the missing exact date-set unions. Same-valued aggregate rows across contexts are not interchangeable. The3,063-record reporting design reuses existing aggregate/registry content;no reporting CSV was created. Original F01–F59 remain unchanged.

### B/C/D architecture implications and decision matrix

| Area | Confirmed evidence / conditional inference | Decision |
| --- | --- | --- |
| Scan cost | A processed948,401,168,billed948,961,280 bytes;CSV15,077,356,851 bytes | Scan cost/cap is not an output-size,RAM,disk or download bound. Keep1GiB cap unchanged. |
| B | Only joint-valid board subset has3 observed values;missing-ID board distribution and user histograms unavailable in A | No measured B output count or assertion that B is small. Prior conditional projection still needs its own preflight/source proof;no redesign/execution here. |
| C | Current A shows ID-valid=ID/class-joint-valid. Summed screen_class left-to-right dependency rows=20,019,212 | At identical source/eligibility/scopes,that is the exact conditional entity_value row count for current C contract,plus summary/user-hist rows. It is an inference from A,not C execution or source transfer proof. |
| D | Current shared A/D contract has57,270,318 keys across coverage,pair,summary,global dependency/temporal rows | Same-source D must provide matching shared fragments,plus two user-hist row types. Plain CSV/in-memory assembly is a substantial additional scalability gate;actual D bytes/user histogram cardinalities unknown. |
| Existing offline assembler | merge_rows builds Python key dictionaries/templates and an output list | Not demonstrated scalable to57m keys;future bounded-memory exact key joins/columnar fragments need separate implementation review. No code change now. |
| Compact layers | Exact pair-based reconstruction already passed on unchanged evidence | Promising artifact architecture;no analytical scope/metric reduction. Must validate a future physical format/manifest before any full migration. |
| Full exact pipeline | D scan gate and lookup/source/user-evidence blockers persist;output expansion adds materialization/local-cost gates | Still BLOCKED / NOT VERIFIED. Optimizing scan alone does not establish operational feasibility or authorize staging. |

The conditional20,019,212 C count adds separately keyed emitted records across scopes/periods/representations;it does not sum monthly distincts to estimate a full-period ID/user cardinality. All-period metrics remain independently keyed and exact.

BigQuery computation/shuffle/result materialization,API download,local CSV parsing,exact joins,temporary disk and repository distribution are separate resources. Output expansion does not retroactively alter the accepted billed bytes. This audit incurred **zero additional BigQuery processed bytes**. B/C/D output estimates/conditional row counts do not constitute new Dry Runs or approved designs. No B/C/D SQL/output contract or infrastructure was redesigned here.

**Recommended next review:** approve artifact ownership/location and an explicit repository exclusion policy,then a bounded physical canonical-Parquet/reconstruction prototype with exact keys/types/NULLs/all-metric reconciliation. Review its measured size/peak workspace before authorizing any full conversion. Do not move/delete the original or execute B/C/D as part of that review. Privacy and common-source/version gates remain separate.

### Complete ranked seven-dimensional profile

Rows below are all316 observed combinations;their exact sum is57,272,473. Unobserved combinations have zero *output rows*,which is not an empirical zero-conversion/identity assertion.

| row_type | family | scope | period_kind | representation | entity_kind | direction | Exact rows | Output share |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `global_dependency` | `mode_unknown` | `event` | `month` | `normalized` | `screen_class` | `left_to_right` | 2555120 | 4.461340% |
| `global_dependency` | `mode_unknown` | `event` | `month` | `raw` | `screen_class` | `left_to_right` | 2555120 | 4.461340% |
| `global_temporal` | `mode_unknown` | `event` | `month` | `normalized` | `screen_class` | `left_to_right` | 2555120 | 4.461340% |
| `global_temporal` | `mode_unknown` | `event` | `month` | `raw` | `screen_class` | `left_to_right` | 2555120 | 4.461340% |
| `relation_pair` | `mode_unknown` | `event` | `month` | `normalized` | `screen_class` | `NULL` | 2555120 | 4.461340% |
| `relation_pair` | `mode_unknown` | `event` | `month` | `raw` | `screen_class` | `NULL` | 2555120 | 4.461340% |
| `global_dependency` | `mode_unknown` | `event` | `all_period` | `normalized` | `screen_class` | `left_to_right` | 2554066 | 4.459500% |
| `global_dependency` | `mode_unknown` | `event` | `all_period` | `raw` | `screen_class` | `left_to_right` | 2554066 | 4.459500% |
| `relation_pair` | `mode_unknown` | `event` | `all_period` | `normalized` | `screen_class` | `NULL` | 2554066 | 4.459500% |
| `relation_pair` | `mode_unknown` | `event` | `all_period` | `raw` | `screen_class` | `NULL` | 2554066 | 4.459500% |
| `global_dependency` | `mode_unknown` | `family` | `month` | `raw` | `screen_class` | `left_to_right` | 1687336 | 2.946155% |
| `global_temporal` | `mode_unknown` | `family` | `month` | `raw` | `screen_class` | `left_to_right` | 1687336 | 2.946155% |
| `relation_pair` | `mode_unknown` | `family` | `month` | `raw` | `screen_class` | `NULL` | 1687336 | 2.946155% |
| `global_dependency` | `mode_unknown` | `family` | `month` | `normalized` | `screen_class` | `left_to_right` | 1687275 | 2.946049% |
| `global_temporal` | `mode_unknown` | `family` | `month` | `normalized` | `screen_class` | `left_to_right` | 1687275 | 2.946049% |
| `relation_pair` | `mode_unknown` | `family` | `month` | `normalized` | `screen_class` | `NULL` | 1687275 | 2.946049% |
| `global_dependency` | `mode_unknown` | `family` | `all_period` | `raw` | `screen_class` | `left_to_right` | 1686815 | 2.945246% |
| `relation_pair` | `mode_unknown` | `family` | `all_period` | `raw` | `screen_class` | `NULL` | 1686815 | 2.945246% |
| `global_dependency` | `mode_unknown` | `family` | `all_period` | `normalized` | `screen_class` | `left_to_right` | 1686754 | 2.945139% |
| `relation_pair` | `mode_unknown` | `family` | `all_period` | `normalized` | `screen_class` | `NULL` | 1686754 | 2.945139% |
| `relation_pair` | `quickplay` | `event` | `month` | `normalized` | `board_screen` | `NULL` | 424178 | 0.740632% |
| `relation_pair` | `quickplay` | `event` | `month` | `raw` | `board_screen` | `NULL` | 424178 | 0.740632% |
| `relation_pair` | `quickplay` | `event` | `all_period` | `normalized` | `board_screen` | `NULL` | 423725 | 0.739841% |
| `relation_pair` | `quickplay` | `event` | `all_period` | `raw` | `board_screen` | `NULL` | 423725 | 0.739841% |
| `global_dependency` | `quickplay` | `event` | `month` | `normalized` | `board_screen` | `right_to_left` | 423080 | 0.738714% |
| `global_dependency` | `quickplay` | `event` | `month` | `normalized` | `screen_class` | `left_to_right` | 423080 | 0.738714% |
| `global_dependency` | `quickplay` | `event` | `month` | `raw` | `board_screen` | `right_to_left` | 423080 | 0.738714% |
| `global_dependency` | `quickplay` | `event` | `month` | `raw` | `screen_class` | `left_to_right` | 423080 | 0.738714% |
| `global_temporal` | `quickplay` | `event` | `month` | `normalized` | `board_screen` | `right_to_left` | 423080 | 0.738714% |
| `global_temporal` | `quickplay` | `event` | `month` | `normalized` | `screen_class` | `left_to_right` | 423080 | 0.738714% |
| `global_temporal` | `quickplay` | `event` | `month` | `raw` | `board_screen` | `right_to_left` | 423080 | 0.738714% |
| `global_temporal` | `quickplay` | `event` | `month` | `raw` | `screen_class` | `left_to_right` | 423080 | 0.738714% |
| `relation_pair` | `quickplay` | `event` | `month` | `normalized` | `screen_class` | `NULL` | 423080 | 0.738714% |
| `relation_pair` | `quickplay` | `event` | `month` | `raw` | `screen_class` | `NULL` | 423080 | 0.738714% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `normalized` | `board_screen` | `right_to_left` | 422624 | 0.737918% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `normalized` | `screen_class` | `left_to_right` | 422624 | 0.737918% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `raw` | `board_screen` | `right_to_left` | 422624 | 0.737918% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `raw` | `screen_class` | `left_to_right` | 422624 | 0.737918% |
| `relation_pair` | `quickplay` | `event` | `all_period` | `normalized` | `screen_class` | `NULL` | 422624 | 0.737918% |
| `relation_pair` | `quickplay` | `event` | `all_period` | `raw` | `screen_class` | `NULL` | 422624 | 0.737918% |
| `relation_pair` | `quickplay` | `family` | `month` | `normalized` | `board_screen` | `NULL` | 298302 | 0.520847% |
| `relation_pair` | `quickplay` | `family` | `month` | `raw` | `board_screen` | `NULL` | 298302 | 0.520847% |
| `relation_pair` | `quickplay` | `family` | `all_period` | `normalized` | `board_screen` | `NULL` | 298111 | 0.520514% |
| `relation_pair` | `quickplay` | `family` | `all_period` | `raw` | `board_screen` | `NULL` | 298111 | 0.520514% |
| `global_dependency` | `quickplay` | `family` | `month` | `normalized` | `board_screen` | `right_to_left` | 297700 | 0.519796% |
| `global_dependency` | `quickplay` | `family` | `month` | `normalized` | `screen_class` | `left_to_right` | 297700 | 0.519796% |
| `global_dependency` | `quickplay` | `family` | `month` | `raw` | `board_screen` | `right_to_left` | 297700 | 0.519796% |
| `global_dependency` | `quickplay` | `family` | `month` | `raw` | `screen_class` | `left_to_right` | 297700 | 0.519796% |
| `global_temporal` | `quickplay` | `family` | `month` | `normalized` | `board_screen` | `right_to_left` | 297700 | 0.519796% |
| `global_temporal` | `quickplay` | `family` | `month` | `normalized` | `screen_class` | `left_to_right` | 297700 | 0.519796% |
| `global_temporal` | `quickplay` | `family` | `month` | `raw` | `board_screen` | `right_to_left` | 297700 | 0.519796% |
| `global_temporal` | `quickplay` | `family` | `month` | `raw` | `screen_class` | `left_to_right` | 297700 | 0.519796% |
| `relation_pair` | `quickplay` | `family` | `month` | `normalized` | `screen_class` | `NULL` | 297700 | 0.519796% |
| `relation_pair` | `quickplay` | `family` | `month` | `raw` | `screen_class` | `NULL` | 297700 | 0.519796% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `normalized` | `board_screen` | `right_to_left` | 297508 | 0.519461% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `normalized` | `screen_class` | `left_to_right` | 297508 | 0.519461% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `raw` | `board_screen` | `right_to_left` | 297508 | 0.519461% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `raw` | `screen_class` | `left_to_right` | 297508 | 0.519461% |
| `relation_pair` | `quickplay` | `family` | `all_period` | `normalized` | `screen_class` | `NULL` | 297508 | 0.519461% |
| `relation_pair` | `quickplay` | `family` | `all_period` | `raw` | `screen_class` | `NULL` | 297508 | 0.519461% |
| `global_dependency` | `normal` | `event` | `month` | `raw` | `screen_class` | `left_to_right` | 25640 | 0.044768% |
| `global_temporal` | `normal` | `event` | `month` | `raw` | `screen_class` | `left_to_right` | 25640 | 0.044768% |
| `relation_pair` | `normal` | `event` | `month` | `raw` | `screen_class` | `NULL` | 25640 | 0.044768% |
| `global_dependency` | `normal` | `event` | `month` | `normalized` | `screen_class` | `left_to_right` | 25627 | 0.044746% |
| `global_temporal` | `normal` | `event` | `month` | `normalized` | `screen_class` | `left_to_right` | 25627 | 0.044746% |
| `relation_pair` | `normal` | `event` | `month` | `normalized` | `screen_class` | `NULL` | 25627 | 0.044746% |
| `global_dependency` | `normal` | `event` | `all_period` | `raw` | `screen_class` | `left_to_right` | 25609 | 0.044714% |
| `relation_pair` | `normal` | `event` | `all_period` | `raw` | `screen_class` | `NULL` | 25609 | 0.044714% |
| `global_dependency` | `normal` | `event` | `all_period` | `normalized` | `screen_class` | `left_to_right` | 25596 | 0.044692% |
| `relation_pair` | `normal` | `event` | `all_period` | `normalized` | `screen_class` | `NULL` | 25596 | 0.044692% |
| `global_dependency` | `normal` | `family` | `month` | `raw` | `screen_class` | `left_to_right` | 17106 | 0.029868% |
| `global_temporal` | `normal` | `family` | `month` | `raw` | `screen_class` | `left_to_right` | 17106 | 0.029868% |
| `relation_pair` | `normal` | `family` | `month` | `raw` | `screen_class` | `NULL` | 17106 | 0.029868% |
| `global_dependency` | `normal` | `family` | `month` | `normalized` | `screen_class` | `left_to_right` | 17096 | 0.029850% |
| `global_temporal` | `normal` | `family` | `month` | `normalized` | `screen_class` | `left_to_right` | 17096 | 0.029850% |
| `relation_pair` | `normal` | `family` | `month` | `normalized` | `screen_class` | `NULL` | 17096 | 0.029850% |
| `global_dependency` | `normal` | `family` | `all_period` | `raw` | `screen_class` | `left_to_right` | 17086 | 0.029833% |
| `relation_pair` | `normal` | `family` | `all_period` | `raw` | `screen_class` | `NULL` | 17086 | 0.029833% |
| `global_dependency` | `normal` | `family` | `all_period` | `normalized` | `screen_class` | `left_to_right` | 17076 | 0.029815% |
| `relation_pair` | `normal` | `family` | `all_period` | `normalized` | `screen_class` | `NULL` | 17076 | 0.029815% |
| `global_dependency` | `mode_unknown` | `event` | `month` | `normalized` | `screen_class` | `right_to_left` | 863 | 0.001507% |
| `global_dependency` | `mode_unknown` | `event` | `month` | `raw` | `screen_class` | `right_to_left` | 863 | 0.001507% |
| `global_temporal` | `mode_unknown` | `event` | `month` | `normalized` | `screen_class` | `right_to_left` | 863 | 0.001507% |
| `global_temporal` | `mode_unknown` | `event` | `month` | `raw` | `screen_class` | `right_to_left` | 863 | 0.001507% |
| `global_dependency` | `mode_unknown` | `family` | `month` | `normalized` | `screen_class` | `right_to_left` | 244 | 0.000426% |
| `global_dependency` | `mode_unknown` | `family` | `month` | `raw` | `screen_class` | `right_to_left` | 244 | 0.000426% |
| `global_temporal` | `mode_unknown` | `family` | `month` | `normalized` | `screen_class` | `right_to_left` | 244 | 0.000426% |
| `global_temporal` | `mode_unknown` | `family` | `month` | `raw` | `screen_class` | `right_to_left` | 244 | 0.000426% |
| `global_dependency` | `mode_unknown` | `event` | `all_period` | `normalized` | `screen_class` | `right_to_left` | 227 | 0.000396% |
| `global_dependency` | `mode_unknown` | `event` | `all_period` | `raw` | `screen_class` | `right_to_left` | 227 | 0.000396% |
| `global_dependency` | `quickplay` | `event` | `month` | `normalized` | `screen_class` | `right_to_left` | 182 | 0.000318% |
| `global_dependency` | `quickplay` | `event` | `month` | `raw` | `screen_class` | `right_to_left` | 182 | 0.000318% |
| `global_temporal` | `quickplay` | `event` | `month` | `normalized` | `screen_class` | `right_to_left` | 182 | 0.000318% |
| `global_temporal` | `quickplay` | `event` | `month` | `raw` | `screen_class` | `right_to_left` | 182 | 0.000318% |
| `global_dependency` | `normal` | `event` | `month` | `normalized` | `screen_class` | `right_to_left` | 120 | 0.000210% |
| `global_dependency` | `normal` | `event` | `month` | `raw` | `screen_class` | `right_to_left` | 120 | 0.000210% |
| `global_temporal` | `normal` | `event` | `month` | `normalized` | `screen_class` | `right_to_left` | 120 | 0.000210% |
| `global_temporal` | `normal` | `event` | `month` | `raw` | `screen_class` | `right_to_left` | 120 | 0.000210% |
| `coverage` | `mode_unknown` | `event` | `month` | `not_applicable` | `not_applicable` | `NULL` | 110 | 0.000192% |
| `presence` | `mode_unknown` | `event` | `month` | `not_applicable` | `screen_class` | `00` | 110 | 0.000192% |
| `presence` | `mode_unknown` | `event` | `month` | `not_applicable` | `screen_class` | `01` | 110 | 0.000192% |
| `presence` | `mode_unknown` | `event` | `month` | `not_applicable` | `screen_class` | `10` | 110 | 0.000192% |
| `presence` | `mode_unknown` | `event` | `month` | `not_applicable` | `screen_class` | `11` | 110 | 0.000192% |
| `parameter_quality` | `mode_unknown` | `event` | `month` | `not_applicable` | `firebase_screen_class` | `NULL` | 106 | 0.000185% |
| `parameter_quality` | `mode_unknown` | `event` | `month` | `not_applicable` | `firebase_screen_id` | `NULL` | 106 | 0.000185% |
| `numeric_quality` | `mode_unknown` | `event` | `month` | `not_applicable` | `screen_id` | `INT64` | 101 | 0.000176% |
| `relation_summary` | `mode_unknown` | `event` | `month` | `normalized` | `screen_class` | `NULL` | 101 | 0.000176% |
| `relation_summary` | `mode_unknown` | `event` | `month` | `raw` | `screen_class` | `NULL` | 101 | 0.000176% |
| `global_dependency` | `quickplay` | `event` | `month` | `normalized` | `board_screen` | `left_to_right` | 90 | 0.000157% |
| `global_dependency` | `quickplay` | `event` | `month` | `raw` | `board_screen` | `left_to_right` | 90 | 0.000157% |
| `global_temporal` | `quickplay` | `event` | `month` | `normalized` | `board_screen` | `left_to_right` | 90 | 0.000157% |
| `global_temporal` | `quickplay` | `event` | `month` | `raw` | `board_screen` | `left_to_right` | 90 | 0.000157% |
| `global_dependency` | `mode_unknown` | `family` | `all_period` | `normalized` | `screen_class` | `right_to_left` | 56 | 0.000098% |
| `global_dependency` | `mode_unknown` | `family` | `all_period` | `raw` | `screen_class` | `right_to_left` | 56 | 0.000098% |
| `global_dependency` | `quickplay` | `family` | `month` | `normalized` | `screen_class` | `right_to_left` | 55 | 0.000096% |
| `global_dependency` | `quickplay` | `family` | `month` | `raw` | `screen_class` | `right_to_left` | 55 | 0.000096% |
| `global_temporal` | `quickplay` | `family` | `month` | `normalized` | `screen_class` | `right_to_left` | 55 | 0.000096% |
| `global_temporal` | `quickplay` | `family` | `month` | `raw` | `screen_class` | `right_to_left` | 55 | 0.000096% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `normalized` | `screen_class` | `right_to_left` | 49 | 0.000086% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `raw` | `screen_class` | `right_to_left` | 49 | 0.000086% |
| `global_dependency` | `normal` | `family` | `month` | `normalized` | `screen_class` | `right_to_left` | 40 | 0.000070% |
| `global_dependency` | `normal` | `family` | `month` | `raw` | `screen_class` | `right_to_left` | 40 | 0.000070% |
| `global_temporal` | `normal` | `family` | `month` | `normalized` | `screen_class` | `right_to_left` | 40 | 0.000070% |
| `global_temporal` | `normal` | `family` | `month` | `raw` | `screen_class` | `right_to_left` | 40 | 0.000070% |
| `global_dependency` | `normal` | `event` | `all_period` | `normalized` | `screen_class` | `right_to_left` | 36 | 0.000063% |
| `global_dependency` | `normal` | `event` | `all_period` | `raw` | `screen_class` | `right_to_left` | 36 | 0.000063% |
| `coverage` | `normal` | `event` | `month` | `not_applicable` | `not_applicable` | `NULL` | 30 | 0.000052% |
| `coverage` | `quickplay` | `event` | `month` | `not_applicable` | `not_applicable` | `NULL` | 30 | 0.000052% |
| `numeric_quality` | `normal` | `event` | `month` | `not_applicable` | `screen_id` | `DOUBLE` | 30 | 0.000052% |
| `numeric_quality` | `normal` | `event` | `month` | `not_applicable` | `screen_id` | `INT64` | 30 | 0.000052% |
| `numeric_quality` | `quickplay` | `event` | `month` | `not_applicable` | `screen_id` | `INT64` | 30 | 0.000052% |
| `parameter_quality` | `normal` | `event` | `month` | `not_applicable` | `firebase_screen_class` | `NULL` | 30 | 0.000052% |
| `parameter_quality` | `normal` | `event` | `month` | `not_applicable` | `firebase_screen_id` | `NULL` | 30 | 0.000052% |
| `parameter_quality` | `quickplay` | `event` | `month` | `not_applicable` | `board` | `NULL` | 30 | 0.000052% |
| `parameter_quality` | `quickplay` | `event` | `month` | `not_applicable` | `firebase_screen_class` | `NULL` | 30 | 0.000052% |
| `parameter_quality` | `quickplay` | `event` | `month` | `not_applicable` | `firebase_screen_id` | `NULL` | 30 | 0.000052% |
| `presence` | `normal` | `event` | `month` | `not_applicable` | `screen_class` | `00` | 30 | 0.000052% |
| `presence` | `normal` | `event` | `month` | `not_applicable` | `screen_class` | `01` | 30 | 0.000052% |
| `presence` | `normal` | `event` | `month` | `not_applicable` | `screen_class` | `10` | 30 | 0.000052% |
| `presence` | `normal` | `event` | `month` | `not_applicable` | `screen_class` | `11` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen` | `00` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen` | `01` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen` | `10` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen` | `11` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `000` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `001` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `010` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `011` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `100` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `101` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `110` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `board_screen_class` | `111` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `screen_class` | `00` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `screen_class` | `01` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `screen_class` | `10` | 30 | 0.000052% |
| `presence` | `quickplay` | `event` | `month` | `not_applicable` | `screen_class` | `11` | 30 | 0.000052% |
| `relation_summary` | `normal` | `event` | `month` | `normalized` | `screen_class` | `NULL` | 30 | 0.000052% |
| `relation_summary` | `normal` | `event` | `month` | `raw` | `screen_class` | `NULL` | 30 | 0.000052% |
| `relation_summary` | `quickplay` | `event` | `month` | `normalized` | `board_screen` | `NULL` | 30 | 0.000052% |
| `relation_summary` | `quickplay` | `event` | `month` | `normalized` | `screen_class` | `NULL` | 30 | 0.000052% |
| `relation_summary` | `quickplay` | `event` | `month` | `raw` | `board_screen` | `NULL` | 30 | 0.000052% |
| `relation_summary` | `quickplay` | `event` | `month` | `raw` | `screen_class` | `NULL` | 30 | 0.000052% |
| `coverage` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `not_applicable` | `NULL` | 22 | 0.000038% |
| `numeric_quality` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `screen_id` | `INT64` | 22 | 0.000038% |
| `parameter_quality` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `firebase_screen_class` | `NULL` | 22 | 0.000038% |
| `parameter_quality` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `firebase_screen_id` | `NULL` | 22 | 0.000038% |
| `presence` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `screen_class` | `00` | 22 | 0.000038% |
| `presence` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `screen_class` | `01` | 22 | 0.000038% |
| `presence` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `screen_class` | `10` | 22 | 0.000038% |
| `presence` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `screen_class` | `11` | 22 | 0.000038% |
| `relation_summary` | `mode_unknown` | `event` | `all_period` | `normalized` | `screen_class` | `NULL` | 22 | 0.000038% |
| `relation_summary` | `mode_unknown` | `event` | `all_period` | `raw` | `screen_class` | `NULL` | 22 | 0.000038% |
| `numeric_quality` | `mode_unknown` | `event` | `month` | `not_applicable` | `screen_id` | `DOUBLE` | 20 | 0.000035% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `normalized` | `board_screen` | `left_to_right` | 18 | 0.000031% |
| `global_dependency` | `quickplay` | `event` | `all_period` | `raw` | `board_screen` | `left_to_right` | 18 | 0.000031% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `normalized` | `screen_class` | `right_to_left` | 15 | 0.000026% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `raw` | `screen_class` | `right_to_left` | 15 | 0.000026% |
| `global_dependency` | `quickplay` | `family` | `month` | `normalized` | `board_screen` | `left_to_right` | 15 | 0.000026% |
| `global_dependency` | `quickplay` | `family` | `month` | `raw` | `board_screen` | `left_to_right` | 15 | 0.000026% |
| `global_temporal` | `quickplay` | `family` | `month` | `normalized` | `board_screen` | `left_to_right` | 15 | 0.000026% |
| `global_temporal` | `quickplay` | `family` | `month` | `raw` | `board_screen` | `left_to_right` | 15 | 0.000026% |
| `global_dependency` | `normal` | `family` | `all_period` | `normalized` | `screen_class` | `right_to_left` | 11 | 0.000019% |
| `global_dependency` | `normal` | `family` | `all_period` | `raw` | `screen_class` | `right_to_left` | 11 | 0.000019% |
| `coverage` | `normal` | `event` | `all_period` | `not_applicable` | `not_applicable` | `NULL` | 6 | 0.000010% |
| `coverage` | `quickplay` | `event` | `all_period` | `not_applicable` | `not_applicable` | `NULL` | 6 | 0.000010% |
| `numeric_quality` | `normal` | `event` | `all_period` | `not_applicable` | `screen_id` | `DOUBLE` | 6 | 0.000010% |
| `numeric_quality` | `normal` | `event` | `all_period` | `not_applicable` | `screen_id` | `INT64` | 6 | 0.000010% |
| `numeric_quality` | `quickplay` | `event` | `all_period` | `not_applicable` | `screen_id` | `INT64` | 6 | 0.000010% |
| `parameter_quality` | `normal` | `event` | `all_period` | `not_applicable` | `firebase_screen_class` | `NULL` | 6 | 0.000010% |
| `parameter_quality` | `normal` | `event` | `all_period` | `not_applicable` | `firebase_screen_id` | `NULL` | 6 | 0.000010% |
| `parameter_quality` | `quickplay` | `event` | `all_period` | `not_applicable` | `board` | `NULL` | 6 | 0.000010% |
| `parameter_quality` | `quickplay` | `event` | `all_period` | `not_applicable` | `firebase_screen_class` | `NULL` | 6 | 0.000010% |
| `parameter_quality` | `quickplay` | `event` | `all_period` | `not_applicable` | `firebase_screen_id` | `NULL` | 6 | 0.000010% |
| `presence` | `normal` | `event` | `all_period` | `not_applicable` | `screen_class` | `00` | 6 | 0.000010% |
| `presence` | `normal` | `event` | `all_period` | `not_applicable` | `screen_class` | `01` | 6 | 0.000010% |
| `presence` | `normal` | `event` | `all_period` | `not_applicable` | `screen_class` | `10` | 6 | 0.000010% |
| `presence` | `normal` | `event` | `all_period` | `not_applicable` | `screen_class` | `11` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen` | `00` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen` | `01` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen` | `10` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen` | `11` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `000` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `001` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `010` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `011` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `100` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `101` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `110` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `board_screen_class` | `111` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `screen_class` | `00` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `screen_class` | `01` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `screen_class` | `10` | 6 | 0.000010% |
| `presence` | `quickplay` | `event` | `all_period` | `not_applicable` | `screen_class` | `11` | 6 | 0.000010% |
| `relation_summary` | `normal` | `event` | `all_period` | `normalized` | `screen_class` | `NULL` | 6 | 0.000010% |
| `relation_summary` | `normal` | `event` | `all_period` | `raw` | `screen_class` | `NULL` | 6 | 0.000010% |
| `relation_summary` | `quickplay` | `event` | `all_period` | `normalized` | `board_screen` | `NULL` | 6 | 0.000010% |
| `relation_summary` | `quickplay` | `event` | `all_period` | `normalized` | `screen_class` | `NULL` | 6 | 0.000010% |
| `relation_summary` | `quickplay` | `event` | `all_period` | `raw` | `board_screen` | `NULL` | 6 | 0.000010% |
| `relation_summary` | `quickplay` | `event` | `all_period` | `raw` | `screen_class` | `NULL` | 6 | 0.000010% |
| `coverage` | `mode_unknown` | `family` | `month` | `not_applicable` | `not_applicable` | `NULL` | 5 | 0.000009% |
| `coverage` | `normal` | `family` | `month` | `not_applicable` | `not_applicable` | `NULL` | 5 | 0.000009% |
| `coverage` | `quickplay` | `family` | `month` | `not_applicable` | `not_applicable` | `NULL` | 5 | 0.000009% |
| `numeric_quality` | `mode_unknown` | `family` | `month` | `not_applicable` | `screen_id` | `DOUBLE` | 5 | 0.000009% |
| `numeric_quality` | `mode_unknown` | `family` | `month` | `not_applicable` | `screen_id` | `INT64` | 5 | 0.000009% |
| `numeric_quality` | `normal` | `family` | `month` | `not_applicable` | `screen_id` | `DOUBLE` | 5 | 0.000009% |
| `numeric_quality` | `normal` | `family` | `month` | `not_applicable` | `screen_id` | `INT64` | 5 | 0.000009% |
| `numeric_quality` | `quickplay` | `family` | `month` | `not_applicable` | `screen_id` | `INT64` | 5 | 0.000009% |
| `parameter_quality` | `mode_unknown` | `family` | `month` | `not_applicable` | `firebase_screen_class` | `NULL` | 5 | 0.000009% |
| `parameter_quality` | `mode_unknown` | `family` | `month` | `not_applicable` | `firebase_screen_id` | `NULL` | 5 | 0.000009% |
| `parameter_quality` | `normal` | `family` | `month` | `not_applicable` | `firebase_screen_class` | `NULL` | 5 | 0.000009% |
| `parameter_quality` | `normal` | `family` | `month` | `not_applicable` | `firebase_screen_id` | `NULL` | 5 | 0.000009% |
| `parameter_quality` | `quickplay` | `family` | `month` | `not_applicable` | `board` | `NULL` | 5 | 0.000009% |
| `parameter_quality` | `quickplay` | `family` | `month` | `not_applicable` | `firebase_screen_class` | `NULL` | 5 | 0.000009% |
| `parameter_quality` | `quickplay` | `family` | `month` | `not_applicable` | `firebase_screen_id` | `NULL` | 5 | 0.000009% |
| `presence` | `mode_unknown` | `family` | `month` | `not_applicable` | `screen_class` | `00` | 5 | 0.000009% |
| `presence` | `mode_unknown` | `family` | `month` | `not_applicable` | `screen_class` | `01` | 5 | 0.000009% |
| `presence` | `mode_unknown` | `family` | `month` | `not_applicable` | `screen_class` | `10` | 5 | 0.000009% |
| `presence` | `mode_unknown` | `family` | `month` | `not_applicable` | `screen_class` | `11` | 5 | 0.000009% |
| `presence` | `normal` | `family` | `month` | `not_applicable` | `screen_class` | `00` | 5 | 0.000009% |
| `presence` | `normal` | `family` | `month` | `not_applicable` | `screen_class` | `01` | 5 | 0.000009% |
| `presence` | `normal` | `family` | `month` | `not_applicable` | `screen_class` | `10` | 5 | 0.000009% |
| `presence` | `normal` | `family` | `month` | `not_applicable` | `screen_class` | `11` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen` | `00` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen` | `01` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen` | `10` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen` | `11` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `000` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `001` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `010` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `011` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `100` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `101` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `110` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `board_screen_class` | `111` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `screen_class` | `00` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `screen_class` | `01` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `screen_class` | `10` | 5 | 0.000009% |
| `presence` | `quickplay` | `family` | `month` | `not_applicable` | `screen_class` | `11` | 5 | 0.000009% |
| `relation_summary` | `mode_unknown` | `family` | `month` | `normalized` | `screen_class` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `mode_unknown` | `family` | `month` | `raw` | `screen_class` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `normal` | `family` | `month` | `normalized` | `screen_class` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `normal` | `family` | `month` | `raw` | `screen_class` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `quickplay` | `family` | `month` | `normalized` | `board_screen` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `quickplay` | `family` | `month` | `normalized` | `screen_class` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `quickplay` | `family` | `month` | `raw` | `board_screen` | `NULL` | 5 | 0.000009% |
| `relation_summary` | `quickplay` | `family` | `month` | `raw` | `screen_class` | `NULL` | 5 | 0.000009% |
| `numeric_quality` | `mode_unknown` | `event` | `all_period` | `not_applicable` | `screen_id` | `DOUBLE` | 4 | 0.000007% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `normalized` | `board_screen` | `left_to_right` | 3 | 0.000005% |
| `global_dependency` | `quickplay` | `family` | `all_period` | `raw` | `board_screen` | `left_to_right` | 3 | 0.000005% |
| `coverage` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `not_applicable` | `NULL` | 1 | 0.000002% |
| `coverage` | `normal` | `family` | `all_period` | `not_applicable` | `not_applicable` | `NULL` | 1 | 0.000002% |
| `coverage` | `quickplay` | `family` | `all_period` | `not_applicable` | `not_applicable` | `NULL` | 1 | 0.000002% |
| `numeric_quality` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `screen_id` | `DOUBLE` | 1 | 0.000002% |
| `numeric_quality` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `screen_id` | `INT64` | 1 | 0.000002% |
| `numeric_quality` | `normal` | `family` | `all_period` | `not_applicable` | `screen_id` | `DOUBLE` | 1 | 0.000002% |
| `numeric_quality` | `normal` | `family` | `all_period` | `not_applicable` | `screen_id` | `INT64` | 1 | 0.000002% |
| `numeric_quality` | `quickplay` | `family` | `all_period` | `not_applicable` | `screen_id` | `INT64` | 1 | 0.000002% |
| `parameter_quality` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `firebase_screen_class` | `NULL` | 1 | 0.000002% |
| `parameter_quality` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `firebase_screen_id` | `NULL` | 1 | 0.000002% |
| `parameter_quality` | `normal` | `family` | `all_period` | `not_applicable` | `firebase_screen_class` | `NULL` | 1 | 0.000002% |
| `parameter_quality` | `normal` | `family` | `all_period` | `not_applicable` | `firebase_screen_id` | `NULL` | 1 | 0.000002% |
| `parameter_quality` | `quickplay` | `family` | `all_period` | `not_applicable` | `board` | `NULL` | 1 | 0.000002% |
| `parameter_quality` | `quickplay` | `family` | `all_period` | `not_applicable` | `firebase_screen_class` | `NULL` | 1 | 0.000002% |
| `parameter_quality` | `quickplay` | `family` | `all_period` | `not_applicable` | `firebase_screen_id` | `NULL` | 1 | 0.000002% |
| `presence` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `screen_class` | `00` | 1 | 0.000002% |
| `presence` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `screen_class` | `01` | 1 | 0.000002% |
| `presence` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `screen_class` | `10` | 1 | 0.000002% |
| `presence` | `mode_unknown` | `family` | `all_period` | `not_applicable` | `screen_class` | `11` | 1 | 0.000002% |
| `presence` | `normal` | `family` | `all_period` | `not_applicable` | `screen_class` | `00` | 1 | 0.000002% |
| `presence` | `normal` | `family` | `all_period` | `not_applicable` | `screen_class` | `01` | 1 | 0.000002% |
| `presence` | `normal` | `family` | `all_period` | `not_applicable` | `screen_class` | `10` | 1 | 0.000002% |
| `presence` | `normal` | `family` | `all_period` | `not_applicable` | `screen_class` | `11` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen` | `00` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen` | `01` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen` | `10` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen` | `11` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `000` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `001` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `010` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `011` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `100` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `101` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `110` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `board_screen_class` | `111` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `screen_class` | `00` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `screen_class` | `01` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `screen_class` | `10` | 1 | 0.000002% |
| `presence` | `quickplay` | `family` | `all_period` | `not_applicable` | `screen_class` | `11` | 1 | 0.000002% |
| `relation_summary` | `mode_unknown` | `family` | `all_period` | `normalized` | `screen_class` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `mode_unknown` | `family` | `all_period` | `raw` | `screen_class` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `normal` | `family` | `all_period` | `normalized` | `screen_class` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `normal` | `family` | `all_period` | `raw` | `screen_class` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `quickplay` | `family` | `all_period` | `normalized` | `board_screen` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `quickplay` | `family` | `all_period` | `normalized` | `screen_class` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `quickplay` | `family` | `all_period` | `raw` | `board_screen` | `NULL` | 1 | 0.000002% |
| `relation_summary` | `quickplay` | `family` | `all_period` | `raw` | `screen_class` | `NULL` | 1 | 0.000002% |

**Audit stop:** only preparation note/progress updated. Original CSV/SQL/receipts/registry and F01–F59 unchanged;no Git-index/ignore edits,deletion,full conversion,reporting CSV,BigQuery jobs/Dry Runs/SELECTs,staging,dependency install,Step2C,PowerBI,git add/commit/push. Bounded Parquet probe files retained under /tmp. Await review.

## Bounded Canonical-Format Prototype — completed checkpoint (2026-12-09)

**Result: bounded prototype PASS.** This is a local storage/reconstruction proof on a deliberately selected closed slice,not a full CSV conversion,representative sample or confirmation of B/C/D feasibility. Full exact pipeline remains BLOCKED / NOT VERIFIED. G00–G15 and F01–F59 are unchanged;no new finding is introduced.

Transport recovery: the prototype process had already exited successfully. On resumption no active prototype/pytest process remained;the repository receipt and private artifact manifest were identical. Canonical file hashes/sizes,current source hash/size and sample-CSV checksum were verified. The successful reconstruction,format measurements and13-test run were **not repeated**. Only remaining documentation/checks were completed. No failed prototype run or data-dependent adjustment was required.

### Repository safety

Added one anchored .gitignore rule: `/unavailable:28a_board_screen_identity.csv`. git check-ignore resolves exactly this rule;CSV28A is untracked and now ignored,not staged. CSV05/13 are not matched by this rule. Other useful processed CSVs remain eligible for versioning. git diff shows only this narrow ignore addition for repository safety;Git index remains unchanged and empty of staged changes. No source move/deletion or Git history change.

### Deterministic bounded selection and closure

[Prototype code](../scripts/prototype_phase2_board_screen_canonical.py),[tests](../tests/test_phase2_board_screen_canonical.py),[saved aggregate receipt — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). Private artifacts and manifest are retained under `PUBLIC_LOCAL_ARTIFACTS/sql28a_canonical_prototype_v1/` (directory0700,files0600). They contain high-cardinality IDs and are not public reporting artifacts or cloud staging.

Selection is fixed before execution:

- All2,377 original metadata rows:coverage,presence,parameter_quality,numeric_quality,including zero-event context scaffolds.
- All derivative/pair rows,all existing months and all_period,both raw/normalized representations,for event-level `level_end`,`level_reset_quickplay`,`in_app_purchase` and family-level `__NORMAL__`.
- Hard limit500,000 selected rows;planned and observed491,368. Input cardinality is checked against the accepted registry. The query retains complete declared contexts,not a bottom-hash subset of determinant/counterpart rows. The earlier compression sample is not reused as a supposedly closed reconstruction sample.

This covers all8 row types,all3 families,event/family scopes,both periods and both mapping representations. It retains actual Normal raw/normalized collapses,Quickplay ambiguous mappings,first observations and original reported-date counts. Mode-unknown derivative coverage is deliberately tiny;other event/family derivative contexts are outside the prototype. Temporal boundaries and missing/duplicate/collision cases are additionally exercised synthetically. No claim of representativeness or universal full-file coverage.

| Original selected row type | Exact rows |
| --- | ---: |
| coverage |222 |
| presence |1,392 |
| parameter_quality |478 |
| numeric_quality |285 |
| relation_pair |195,576 |
| relation_summary |52 |
| global_dependency |195,474 |
| global_temporal |97,889 |
| **Total** |**491,368** |

Before prototype writes237,568,000,000 bytes were free. Existing DuckDB2.0.1 used a configured512MB memory limit,two threads and a private local scratch path;gzip copies stream in1MiB blocks. Selected CSV has an additional256MiB byte budget. Actual total peak RSS and full-scale resource requirements were not measured. Reading/hashing the full CSV to select a bounded slice does not convert it. No dependency was installed or changed.

### Canonical schema,grains and keys

| Canonical file | Rows | Grain / exact key | Fields and retained semantics |
| --- | ---: | --- | --- |
| contexts.parquet |222 |context_id;also unique(family,scope,event_name,period_kind,reported_month),NULL-aware |Stable deterministic BIGINT surrogate and all5 original context fields;reported_month DATE,NULL for all_period. Empty metadata contexts remain present. |
| metadata.parquet |2,377 |Original12-column NULL-aware key |All13 original columns for the4 metadata row types;metrics_json VARCHAR retained exactly,including JSON numeric/string encodings,booleans,NULL and exact INT64 extrema. |
| pair_facts.parquet |195,576 |(context_id,representation,relation,left_key,right_key) |event_count BIGINT,reported_dates BIGINT;exact VARCHAR key strings for raw typed JSON/normalized IDs and original board/class case/whitespace. No raw→normalized key rewrite. |

Total198,175 physical canonical rows includes222 dictionary rows. Pair/metadata evidence is197,953 records;the difference from491,368 is regenerated derivative materialization,not dropped metrics. Both raw/normalized pair facts and event/family/all_period/month pair facts remain stored independently. In particular,normalized or pooled distinct-date counts are **not** constructed by summing raw-variant,event or monthly distinct-count marginals.

### Reconstruction contract and exactness checks

Canonical files were written to Parquet,then reloaded as views. Reconstruction used **the reloaded files**,not merely original in-memory canonical tables:

1. Validate uniqueness of context_id and its semantic context key,pair key and metadata key. Reject NULL/blank counterparts,missing context foreign keys and invalid count/date bounds. Duplicate rows,even identical ones,are errors;there is no deduplication to make tests pass.
2. Expand each stored pair into both determinant orientations. Rebuild exact counterpart_count from actual counterpart sets and event_count from pair weights.
3. Rebuild pair-degree fields and relation_summary cardinalities,ambiguous determinants and affected-event mass. Verify JOIN output count equals input pair count;context or degree JOIN multiplication is rejected.
4. From complete monthly pair sets,compute previous **observed** month and exact added/removed counterpart sets. Preserve first-observation NULLs,calendar-gap flags and all original event/family/representation partitions. Do not invent missing-month observations or infer renaming.
5. Re-emit original row types and original13-column schema. Compare original/reconstructed names/types,unique12-column NULL-aware keys,cardinality and field values. Derivative JSON key sets,scalar JSON types and values are compared independently of object field ordering;metadata JSON text must remain exact. No approximate checks or hash-only equality substitute for value comparisons.

**491,368 original versus491,368 reconstructed records;0 mismatches.** Duplicate and JOIN multiplication checks PASS. reported_month remains DATE,bucket BIGINT with NULLs,metrics_json VARCHAR. Large signed INT64/raw typed ID strings are preserved literally without float conversion. This preserves logical records;it does not assert byte-identical reconstructed CSV ordering/JSON object serialization. L0 retains the original byte checksum.

[13 regression tests](../tests/test_phase2_board_screen_canonical.py): **13 PASS,3 subtests PASS**. Cases include complete source-schema fixture;source/canonical duplicates;duplicate-context JOIN multiplication;missing context/NULL counterpart rejection;raw INT64/DOUBLE collision with retained normalized reported_dates=1 rather than incorrectly summing two date counts;independent event/family date counts;June→August previous-observed gap and first-observation NULL;wide positive/negative INT64 key strings;metadata numeric representation;NULL versus0 and boolean versusnumeric JSON;changed/lost counterpart mismatch;and CSV/gzip/both Parquet round trips. These test results were preserved from the successful pre-interruption run;pytest failed cache is empty.

If a real mismatch occurs,the implementation writes failure.json and raises;it does not adapt selection,relax assertions,overwrite output or rerun with adjusted data. An existing output directory is rejected. No such mismatch occurred for the actual prototype.

### Same bounded-record-set format measurements

All four measurements below contain the same491,368 selected original records,not different samples. CSV uses explicit schema on re-read;Parquet preserves DATE/BIGINT/VARCHAR types. Raw numeric identifier representations remain VARCHAR. ZSTD level3 and SNAPPY use8,192-row groups;gzip level6 has deterministic mtime0. Output files were newly created and retained,no existing file overwritten/deleted.

| Full bounded sample format | Measured bytes | CSV/format sample ratio | Round trip |
| --- | ---: | ---: | --- |
| CSV |127,339,207 |1.000000 |491,368 rows,0 mismatches |
| gzip CSV |5,644,586 |22.559530 |Decompressed bytes match sample CSV SHA256 |
| Parquet ZSTD |4,352,787 |29.254638 |491,368 rows,0 mismatches |
| Parquet SNAPPY |8,536,735 |14.916617 |491,368 rows,0 mismatches |

The three-file canonical ZSTD bundle is **1,895,976 bytes**,and reconstructs all491,368 selected original records exactly. That bundle stores a different physical schema/row count,so its size is reported separately from the four same-record-set format measurements. All three canonical Parquet files also passed their own EXCEPT ALL round trips;hashes are retained in the receipt. No sample ratio is extrapolated to an actual full-file size.

Sample CSV SHA256=`0bfb078984a363fdb4bae3e2db7726aaac95f0c5aee9861e9e98a51f6769d250`. Source CSV28A before/after and on recovery remains15,077,356,851 bytes,SHA256=`36dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250`. Source was neither moved nor rewritten. Prototype receipt/canonical manifest agree;all canonical file size/hash checks pass after transport recovery.

### Limits,remaining blockers and next review

This proves exact bounded storage/reconstruction for declared closed contexts only. It does not certify full-conversion compressed size,full-file peak RAM/disk/time,all identifier distributions,common source versions,private user-scoped metrics or a scalable complete A/D merge. All G00–G15 findings/statuses and F01–F59 remain intact;storage format success does not turn G14/G15 into PASS or rescue the failed board lookup. No new empirical finding is added.

Recommended next step: review this bounded contract and retained artifacts,then separately authorize a larger bounded/sharded storage trial and durable private artifact ownership/location plan if desired. Preserve exact closed-context selection,all-metric reconstruction and original L0 evidence. Full conversion is not automatically authorized;B/C/D and Step2C remain outside scope. Full exact pipeline remains BLOCKED / NOT VERIFIED.

Created prototype script,test file and small aggregate receipt;updated .gitignore,this note and progress only. Other dirty/untracked working-tree files belong to earlier accepted steps and were retained. No BigQuery jobs/Dry Runs/SELECTs,full-file conversion,source deletion/move,dependency installation,B/C/D,cloud staging,Step2C,PowerBI,git add/commit/push. Stop awaiting review.


## Sharded Canonical-Format Trial — bounded result (2026-12-09)

**Trial PASS:1,968,235 original CSV28A aggregate rows reconstructed,0 mismatches.** This is not1,968,235 underlying GA4 events. Full exact pipeline remains BLOCKED / NOT VERIFIED. No full-file conversion,BigQuery jobs/Dry Runs/SELECTs,B/C/D,cloud staging,dependency installation,Step2C,PowerBI orgit add/commit/push. Original CSV not moved,deleted or modified. G00–G15 and F01–F59 preserved;no new finding.

[Trial plan/data manifest — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence),[resource/checkpoint/date review — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence),[frozen trial code](../scripts/trial_phase2_board_screen_sharded.py),[explicit bounded-comparison revision/resumer](../scripts/resume_phase2_board_screen_sharded.py). Private trial artifacts are retained under `PUBLIC_LOCAL_ARTIFACTS/sql28a_sharded_trial_v1/` with0700 directory/0600 files. The earlier491,368-row prototype and its four-format benchmarks were verified by receipt/hash,not repeated.

### Resources and deterministic selection

Physical RAM17,179,869,184 bytes (16GiB);available RAM at frozen-plan capture6,725,943,296 bytes. Free disk237,568,000,000 bytes before trial writes;initialdf reported221GiB available. Existing DuckDB2.0.1 and installed psutil used;no dependencies/system settings changed. DuckDB cap512MB,two threads per sequential worker. OS process RSS is measured separately from DuckDB's allocator budget.

Hard selected-row cap2,000,000. The original CSV is streamed for fixed selection and hashed;only the bounded selection is materialized. Global metadata2,377 rows is retained once. Logical derivative groups are whole(family,scope,event_name) groups across all reported months/all_period,both raw/normalized representations and applicable relations. Exact expected row counts come from the accepted unchanged-source registry;LIMIT2,000,001 is a fail-closed guard,never an accepted truncation.

| Logical group | Derivative original rows | Canonical pair facts | Physical files | Prior uncommitted attempts preserved |
| --- | --- | --- | --- | --- |
| family/__NORMAL__ | 171124 | 68364 | 4 | 0 |
| event/level_complete_quickplay | 861968 | 344950 | 4 | 1 |
| event/level_retry_quickplay | 577874 | 231096 | 4 | 1 |
| event/level_reset_quickplay | 272798 | 109248 | 4 | 0 |
| event/post_score | 82094 | 32774 | 4 | 0 |

All derivative groups plus2,377 original metadata rows reconcile to1,968,235. Canonical pair facts786,432. Source families/scopes/periods/representations and original13-column/12-column NULL-aware keys remain intact. This is a deliberately selected nonrepresentative trial;mode-unknown's large high-cardinality groups and complete Quickplay family pool were not tested.

### Logical closure,physical sharding and cross-shard dependencies

Each logical group has4 physical pair files (20 total),routed by the first32 bits of SHA256 of an explicitly ordered JSON encoding of the full semantic context,representation,relation,left key and right key,modulo4. Full keys/values remain stored;hashes are **routing only**,not approximate identities. Routing expression and DuckDB/code versions are in the immutable plan. Duplicate source/canonical keys are rejected,not deduplicated.

Counterpart sets and temporal histories intentionally cross physical files. They are never finalized within a physical part:all4 verified parts are gathered for a complete logical group before reconstruction. Exact key-multiset comparison verifies physical sharding changed neither records nor weights. Logical groups have separate scope/event keys,so no family metric is derived by adding event metrics;global metadata/context dictionary are shared inputs. Both raw/normalized and allperiod/month pair facts retain their own reported_dates counts.

Measured cross-shard evidence:

| Check | Actual result |
| --- | --- |
| Split determinant/context/direction groups | 1054 |
| Ambiguities hidden by local-only part degrees | 592 |
| Repeated determinant-history groups | 602 |
| Histories distributed across physical parts | 476 |
| Exact reconstructed temporal comparison rows | 798 |
| Preserved calendar-gap flags | 4 |
| Raw-variant collision pair groups | 20 |
| Collision groups crossing physical parts | 16 |
| Groups where sum(raw reported_dates)>stored normalized reported_dates | 20 |
| Such nonadditive groups crossing physical parts | 16 |
| Exact date-union bound violations | 0 |

These are engineering group counts with repeated contexts/directions/representations,not unique users or attempts. Date diagnostics prove naive count summation fails on20 actual groups,16 cross-part. Bounds max(raw count)<=normalized count<=sum(raw counts) hold. A contains counts,not underlying DATE sets;actual day membership/explicit union reconstruction remains NOT VERIFIED. No unknown union was fabricated:each authoritative pair-date count remains atomic and is compared exactly to the original. Synthetic overlapping date sets also verify exact union differs from sum of part counts. Previous-observed versus previous-calendar month,first-observation NULLs and gap flags are reconstructed from complete monthly counterpart sets.

### Exact reconstruction and observed memory failure

All5 logical shards and their stored Parquet outputs passed exact reconstruction and round trip. Global assembly uses metadata once plus the5 derivative outputs. Final comparison:1,968,235 original versus1,968,235 reconstructed rows;0 schema/type/key/NULL/value/cardinality mismatches. Duplicate and missing records are checked with exact keys and full outer joins;no metric is omitted or approximated. Source reported_dates and raw numeric encodings remain exact.

**A real failure is retained,not hidden:** the first implementation committed group0,then hit DuckDB OutOfMemory during the unpartitioned key/value comparison of group1 (861,968 rows),at486.4MiB of its488.2MiB effective allocator limit. No data mismatch was reported. Reconstruction groups were correct;the validation workset exceeded the memory budget.

Versioned validation revision002 preserves the frozen source,selection,schemas,canonicalization,reconstruction and routing. It releases only transient reconstructable DuckDB work tables after reconstruction,then partitions **output comparison** into16 deterministic SHA256 full-key buckets. Identical keys always route together;each bucket runs the same exact schema/type/key/value checks,and bucket counts reconcile to the complete output. Hash collisions do not equate distinct keys. No assertion was weakened and no counterpart/temporal group was truncated. The original plan and failure run receipt remain immutable;the separate revision policy records the new comparator's checksum.

### Checkpoint,resume and idempotence proof

Immutable INPUT_COMMITTED seals selected input,context dictionary,metadata and canonical pairs with rows/sizes/SHA256. Each logical group writes into a fresh attempt directory;only after exact checks succeeds is its COMMITTED receipt written. Uncommitted attempts are never read as authoritative data or overwritten.

- Run001:group0 committed;group1 comparison OOM,partial attempt retained.
- Run002 under revision002:group0 REUSED,group1 rebuilt in attempt002 and committed. Intentional checkpoint stop after2 groups;an explicitly labelled non-data marker leaves group2 attempt001 uncommitted.
- Run003:new process verifies sealed inputs and committed groups0/1,reuses them,builds group2 in attempt002,preserves both old attempts,and completes groups3/4 plus global comparison.
- Run004:IDEMPOTENT_REUSE;all5 groups reused,executed list empty,no reconstruction/format benchmark rerun. All29 input/canonical/output data artifacts retain identical size,SHA256 andmtime_ns before/after global validation and the no-op resume. New run/audit receipts are the only intended resume side effect.

Checksums bind the plan,input artifacts,code versions and group receipts;missing/corrupt/wrong-group receipts fail closed. Input ingestion must itself reach INPUT_COMMITTED;recovery of an interruption before that seal is not certified and requires manual review/new attempt namespace. This trial tests both a genuine post-input failure and a deliberately uncommitted logical attempt.

New sharding/comparator suite: **10 tests PASS**. Includes closed selection bound,split-FD counterexample,overlapping-date union,actual partition/reconstruction,committed-shard idempotence,uncommitted-attempt preservation,tampered-artifact rejection,full-key comparison partitioning,duplicates,changed values,NULL and boolean/numeric type distinction. Earlier successful prototype format benchmarks were not rerun.

### Measured rows,compressed bytes,time,memory and disk

ZSTD level3,row groups8,192;no new CSV/gzip/SNAPPY benchmark. Physical sizes below have different roles and are not interchangeable compression ratios.

| Artifact / role | Measured bytes |
| --- | --- |
| Selected-original input Parquet (1,968,235 rows) | 18747623 |
| 20 committed physical pair-fact files (786,432 facts) | 8362859 |
| Shared metadata (2,377 rows) | 56329 |
| Shared context dictionary (222 rows) | 2332 |
| Sharded canonical bundle (parts+metadata+dictionary) | 8421520 |
| 5 reconstructed derivative Parquet outputs | 21328189 |
| Complete semantic output including shared metadata | 21384518 |

| Resource / definition | Measured value |
| --- | --- |
| Active process elapsed including initial failed attempt | 547.845024 seconds |
| Active elapsed excluding failed run | 500.134209 seconds |
| Calendar elapsed including repair/operator pauses | 1303.196194 seconds |
| Peak trial-process RSS across runs,getrusage highwater | 780812288 bytes |
| Successful worker peak RSS | 699564032 bytes |
| Observed work/spill apparent-byte peak | 438874112 bytes |
| Observed complete trial-directory apparent-byte peak | 471736441 bytes |

RSS includes DuckDB/Python/library overhead and is not the512MB allocator cap. It excludes OS filesystem cache and separate test/diagnostic processes. Disk peaks use actual apparent file lengths sampled every100ms plus end-of-run observations;short transients may be missed,and filesystem allocated-block highwater is not measured. The raw per-phase/run measurements are in review receipt. Failed/partial attempts and work database are retained for review;their bytes are counted in directory/work figures but not claimed as necessary compact evidence. Global input/checkpoint copies also explain why the full trial directory is larger than the canonical bundle.

Original CSV28A remains15,077,356,851 bytes,SHA25636dfff6dde1d0dffa9c8fe529e06f98e5ef1ec6f3bfb7716abccf658888b9250 before/after. Input row selection and all compressed byte counts are measured,not projections of the full file.

### Artifact manifest and full-scale feasibility

The manifest prototype has an immutable plan (source/checksum/size,selected groups/row bound,routing,code hashes,tool versions,resource limits),sealed global inputs,per-group attempt/file/row/hash receipts,a separate validation-revision receipt,COMPLETE exact-comparison result,and per-invocation resource/reuse receipts. The repository review receipt links source SQL checksum and original execution job receipt without credentials or per-ID data. Full private data remains local under/tmp;durable external ownership/location is still a proposal,not a migration performed here.

| Question | Assessment |
| --- | --- |
| Complete groups below2m input rows | PASS for these5 logical groups;1,968,235 selected aggregate rows,no truncation. |
| Exact reconstruction across physical parts | PASS for all selected rows;FD/date/temporal cross-part cases exercised. |
| 512MB local execution | Revised bounded comparison completed;initial unpartitioned comparison demonstrably failed. Process RSS higher than allocator budget;actual highwaters recorded. |
| Checkpoint/resume | PASS after sealed input,including actual OOM recovery,uncommitted attempt and unchanged29 data artifacts. Pre-seal input recovery unverified. |
| Full57,272,473-row conversion | NOT VERIFIED. Nonrepresentative contexts,larger mode-unknown/Quickplay family groups and nonlinear join/spill/compression costs prevent treating sample ratios or time multipliers as facts. |
| Full pipeline/B/C/D | Still BLOCKED / NOT VERIFIED. Storage proof does not certify source transfer,user-scoped evidence,board lookup,scan gate or new query output contracts. |

No numerical full-file byte/time/RSS forecast is presented as measured. Current free disk alone does not certify full-conversion peak workspace. A future full-scale plan should use explicit typed canonical layouts,immutable per-shard manifests,external-memory reducers and pre-materialized key-partition validation rather than repeated full-source hashing,then test the largest relevant closed groups under a separately approved resource budget. It must preserve per-direction counterpart-set unions and independently stored reported-date counts;no sum of monthly ID/date marginals can replace them.

**Next review:** accept the versioned comparator/recovery evidence and resource definitions,then separately authorize a largest-group bounded trial or a full-scale resource/storage plan. No full conversion or B/C/D execution is authorized by this result. Existing .gitignore protection of CSV28A remains active;Git index unchanged. Original SQL/CSV,earlier receipts/prototype,G00–G15,F01–F59,Phase1 anddependencies unchanged. Stop for review.
