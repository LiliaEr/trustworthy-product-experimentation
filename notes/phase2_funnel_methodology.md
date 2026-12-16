# Phase 2.7 — Funnel Definition & Feasibility

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Current checkpoint2026-12-08: **Step2A Completed;Step2B cost redesign measured:unified/B/C/D1.063757733GiB>1GiB;A0.883267418GiB passes only as partial output. Full pipeline BLOCKED;no SELECT/staging/Step2C.** [SQL28 redesign/cost/coverage contract](phase2_board_screen_identity_preparation.md#cost-optimization--redesign--measured-review). F01–F57 unchanged;separate execution authorization required.

Дата: 2026-12-08. **Step 1 Completed — methodological preparation only; Phase 2.7 In Progress; Step 2 not started.** Baseline branch `phase-2-floodit`, HEAD at intake `513ac7c`. Phase 2.6 remains Completed for local technical validation; its Requires Validation interpretation is unchanged.

## 1. Scope, evidence authority and readiness criteria

Источник существующих результатов: `firebase-public-project.analytics_153293282.events_*`, suffix window 20180612–20181003. Только существующие локальные SQL, CSV и документы Phase 2. Исходные последовательности событий и значения board/level_name на уровне записей локально не выгружены. Никакая воронка, matched-attempt conversion или stage-loss/bottleneck metric на этом шаге не рассчитана. Разрешены только иллюстративные локальные emission ratios и проверка существующих агрегатов.

Evidence priority: существующий SQL определяет scope/вычисление; сохранённый CSV подтверждает числовой результат; methodology/definitions определяют опубликованный контракт; taxonomy/name даёт гипотезу о бизнес-семантике. Ни имя события, ни coverage=100%, ни воспроизводимость SQL не подтверждают реальное значение outcome, полноту capture или уникальность attempt.

| Status | Критерий для указанного estimand | Что статус не означает |
| --- | --- | --- |
| Feasible | Нужные свойства grain, denominator, eligibility и mappings уже подтверждены имеющимся evidence; результат можно корректно получить в явно ограниченной recorded-data постановке | Не сертифицирует реальное поведение, репрезентативность или причинность |
| Requires Validation | Есть правдоподобный измеримый recorded-data контракт и необходимые поля; порядок, значения, пересечения или semantic mapping ещё требуют конкретных проверок | Не разрешает считать событие matched outcome или публиковать conversion сейчас |
| Blocked | Для заявленного estimand отсутствует подтверждённая идентичность/связь/бизнес-семантика; замена grain меняет вопрос | Не доказывает невозможность более узкой descriptive proxy; блокировка может требовать instrumentation evidence, а не только нового SQL |

**Ни один из семи ordered business funnels сейчас не получает Feasible.** Feasible относятся только к уже определённым descriptive diagnostics: emission counts, marginal distinct-ID counts, event/key coverage, event ratios и unordered G⊆O recorded-presence share. У каждого кандидата ниже разделены ограниченный user-level proxy и более сильная attempt/business трактовка.

### Reviewed local evidence

| Evidence | Что изучено / подтверждено | Чего evidence не содержит |
| --- | --- | --- |
| [SQL05](../sql/phase2/05_event_inventory.sql) / [CSV05 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | 37 labels; event counts, distinct IDs, active dates | joint ID sets, chronology, attempt links |
| [SQL06](../sql/phase2/06_nested_schema.sql) / [CSV06](../data/processed/phase2/06_nested_schema.csv) | first-table nested schema, 55 paths | value coverage across 114 days |
| [SQL07](../sql/phase2/07_event_parameter_inventory_sample.sql) / [CSV07 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | 162 event/key rows on 2018-06-12 only | whole-period cardinalities or joint parameter values |
| [SQL08](../sql/phase2/08_schema_consistency.sql) / [CSV08](../data/processed/phase2/08_schema_consistency.csv) | schema variants across 114 tables; union20 top-level fields | chronological migration or ordering reliability |
| [SQL09](../sql/phase2/09_daily_data_quality.sql) / [CSV09](../data/processed/phase2/09_daily_data_quality.csv) | 114×50,000 rows; no invalid ID/date/name or suffix mismatch | completeness of gameplay capture |
| [SQL10](../sql/phase2/10_timestamp_quality.sql) / [CSV10](../data/processed/phase2/10_timestamp_quality.csv) | timestamp validity, UTC extrema, date offsets, first-touch inversions | event order within ties, client causal order |
| [SQL11](../sql/phase2/11_duplicate_candidates.sql) / [CSV11](../data/processed/phase2/11_duplicate_candidates.csv) | 207 repeated candidate groups /414 rows /207 excess; max2 | payload equality or semantic duplicates |
| [SQL12](../sql/phase2/12_cohort_eligibility.sql) / [CSV12 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | first_open repeat/earlier activity/first-touch evidence | acquisition→gameplay sequences |
| [SQL13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | 37 event summaries +205 event/key rows;52 keys; presence/storage integrity | joint row-level missingness, cardinality, board reuse |
| [SQL14](../sql/phase2/14_numeric_parameter_quality.sql) / [CSV14 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) | 31 event/key/type numeric summaries | row-level associations, level transitions or screen-ID exactness |
| [SQL17](../sql/phase2/17_event_gap_analysis.sql) / [CSV17](../data/processed/phase2/17_event_gap_analysis.csv) | O/E/G event/ID totals and zero gaps290/154/152 | gameplay-specific transition types or original arrival order |
| [SQL18](../sql/phase2/18_session_reconstruction.sql), [CSV18](../data/processed/phase2/18_session_reconstruction.csv), [sessionization](phase2_sessionization.md) | weighted timestamp compression; >30min gap convention;15/60 sensitivity in SQL19; reported start dates in SQL20 | validated session/attempt ID; no chronological stages after timestamp compression |
| [cohort methodology](phase2_cohort_methodology.md), [final cohort validation](phase2_cohort_retention_validation.md), SQL22–26 | C all-event membership; first-open anomalies; reported/UTC separation; maturity/censoring limitations | acquisition proof or funnel membership |
| [taxonomy](phase2_event_taxonomy.md), [dictionary](phase2_data_dictionary.md), [activity definitions](phase2_activity_definitions.md), [metric definitions](phase2_metric_definitions.md), [quality report](phase2_data_quality_report.md), [product report](../reports/phase2_product_analytics_report.md) | controlling definitions, tentative semantics, F19 attempt-conversion block, F01–F55 caveats | instrumentation ground truth |

SQL06/07 are first-day evidence; SQL08/13/14 govern whole-period structural feasibility. Ни first-day absence, ни first-day type нельзя переносить на весь период вместо CSV13. No explicit attempt_id/session_id/level_id key was found among 52 retained parameter names; no validated top-level substitute exists. This is snapshot evidence, not proof that the original application has no such concept.

## 2. Funnel candidate feasibility matrix

The main status refers to the operational construction written here, not just its event names.

| Candidate | Proposed grain / ordered path | Status now | Blocking / validation condition |
| --- | --- | --- | --- |
| Acquisition & Activation | ID: first recorded first_open → later recorded level_start of either mode | Requires Validation for recorded-open activation proxy; true acquisition/install funnel Blocked | first_open not verified install; same-ID chronology and entry follow-up unmeasured; campaign join/attribution not established |
| Observed Activity to Gameplay | ID: first observed timestamp → later E∖G event → later G event; two-stage O→G also reported separately | Requires Validation | E includes G, so strict stages need explicit E∖G; entry can already be G; co-presence is not temporal conversion |
| Level Progression | ID in Normal mode: start(level1) → complete(level1) → start(level2) | Requires Validation for recorded level-path proxy; true mastery progression not established | normalize numeric level; validate level/name mapping, jumps/regressions and sequence; completion semantics unresolved |
| Normal Mode Gameplay | ID×first-start-level: first level_start(L) → later level_complete(L) | Requires Validation user-level; matched-attempt conversion Blocked | same-level ordered membership unmeasured; repeated attempts can intervene; no validated attempt identity |
| Quickplay Gameplay | ID×first-start-board: first level_start_quickplay(B) → later level_complete_quickplay(B) | Requires Validation user-level board-label sequence; matched-attempt conversion Blocked | board full coverage but blankness/reuse/collisions/semantics unprofiled; board is not attempt ID |
| Gameplay Attempt Outcome Analysis | attempt: start → mutually resolved terminal recorded outcome; end/retry/reset diagnostic branches | Blocked | start episode identity, terminal meanings, precedence and exclusive outcomes absent |
| Retry & Recovery | failed attempt/episode → retry marker → subsequent start → linked completion | Blocked for recovery of attempts; ID-level same-label sequence Requires Validation | fail/retry/start linkage and retry meaning absent; no validated boundary or recovered attempt |

Feasible companion diagnostics remain separate from this matrix's ordered-funnel estimands. These statuses are not product-performance judgments.

## 3. Shared analytical contract — proposed, not implemented

### Identity, clocks, entry and follow-up

- Exact non-NULL/nonblank `user_pseudo_id`; TRIM only tests emptiness, never merges IDs. Entity=recorded pseudonymous identifier, not person/device lifetime. Preserve invalid-state diagnostics even if zero in current audit.
- Source rows remain original recorded events; preserve event_name and typed payloads. Do not join event_params and user_properties through simultaneous UNNEST. Extract keys within original row, flag missing/multi-slot/repeated-key separately, then sequence. No baseline deletion of duplicate candidates.
- **Order:** positive safely representable `event_timestamp` in integer microseconds; UTC only for duration arithmetic. Reported event_date remains reporting label, timezone unknown, not an ordering tiebreaker. Preserve suffix lineage. No artificial reset at midnight, table boundary or date change.
- **Provisional primary eligibility window:** UTC `[2018-06-13 00:00:00Z, 2018-10-03 00:00:00Z)`, covering June13–October2 as in SQL26. This is a conservative convention, not a guarantee of complete interior days. Edge-inclusive UTC `[2018-06-12,2018-10-04)` can be a separately labelled sensitivity; raw observed UTC timestamps extend into October4. No automatic transfer of reported October3 cutoff to UTC.
- Choose first entry from **all available source history first**, then test if that entry is in the eligibility window. Do not re-anchor an ID at a later event merely because its first entry is outside the chosen window. A separate recurrent episode estimand can be defined later; it must not overwrite first-occurrence results.
- For a fixed maximum elapsed window W, require entry `t0>=L` and `t0+W<=U`, with U exclusive. Qualifying successors satisfy strict increasing timestamps and `t0 < tj < t0+W`. Thus events exactly at the deadline are excluded by proposal; eligibility at deadline=U is consistent. This half-open convention and alternative inclusive endpoints must be tested before implementation.
- First-timestamp O entry is distinct from cohort C reported-date anchor: minimum UTC event timestamp and minimum reported event_date need not identify the same record. Do not silently substitute dates from CSV23 for activation start timestamps.
- Window maturity is assessed from the entry for **all** included IDs, never from whether an outcome happened early. Immature entries are a separate censored population, not nonconverters; mature windows still have unknown capture. No observed qualifying path means “no qualifying recorded path”, not abandonment/churn.
- For window sensitivity report both horizon-specific eligible populations and a common population mature at largest W; otherwise longer/shorter comparisons confound follow-up and composition. Publish counts excluded for each reason. Calendar grouping uses the entry event's reported date; target-date or outcome-date grouping is separate.

### Metric formulas and handling of repeated occurrences

For one named candidate/mode/label/window/tie policy, let D be the eligible entry entities with sufficient nominal follow-up. Let S1=D and Sj be the subset that admits an ordered path through all stages1..j. Choose the earliest strictly later event at each next stage under fixed label/mode constraints, with one shared deadline anchored at t0. For these fixed predicates, earliest-successor selection leaves the largest remaining time budget; recurrence/label-changing rules require separate validation. Do not reset the clock after every intermediate event.

- Stage count `Nj=|Sj|`; overall recorded-path share to stage j=`Nj/N1`; step share=`Nj/N(j−1)`. Zero denominator→NULL; fully specified eligible population with no observed successor→0. Unit=fraction, display %. Counts are distinct **entry entities**, not events.
- Closed ordered cohort implies `S(j+1)⊆Sj`, hence nonincreasing stage counts; this is a property of the constructed funnel, not survival or Classic Retention. Event counts by type need not be monotone. Do not apply a funnel monotonicity check to Phase2.6 exact-day retention.
- For candidates C1–C3 choose one first entry per ID per candidate; for C4–C5 also freeze label from that first start, keeping a single entry per ID in each mode. Additional starts are diagnostic/recurrent observations and cannot inflate first-entry denominators. A future ID×label analysis has another grain and weights multi-label IDs differently.
- Outcomes matching a later replay of the same label can satisfy a user-level path but do **not** prove completion of the initial attempt. User-level matching must be labelled accordingly, even when stage counts reconcile.
- Recurrent episodes/attempts would need a defensible segmentation rule and one-to-one assignment; do not instantiate such IDs in Step1. An event must not complete several inferred attempts. Unknown/unmatched/ambiguous/censored are explicit categories, never automatically fail.
- Event-count ratio=`number of event B rows / number of event A rows`, possibly >1. Neither a probability nor a matched user/attempt rate. A ratio of marginal event-specific unique-user counts also lacks numerator membership and order; it is not user conversion.

### Design distinctions

| Dimension | Proposed primary / alternatives | Interpretation consequence |
| --- | --- | --- |
| user-level vs attempt-level | first qualifying path per ID versus one identified play episode | user can retry many times before converting; user success cannot estimate attempt success |
| closed vs open | closed: only entry cohort reaches later stages; open: later-stage entrants admitted in separate view | open-stage audiences are not nested; cannot divide arbitrary marginal stage audiences as closed conversion |
| ordered vs unordered | ordered strict timestamps versus any co-presence in window | unordered does not establish a path or temporal drop-off |
| direct vs indirect | indirect allows intervening recorded events; direct requires next relevant timestamp group to match stage | define “relevant” event universe explicitly; raw-event-direct differs from gameplay-direct; do not filter away retries/fails/mode switches and still call the sequence direct |
| same-mode vs cross-mode | C4/C5 mode-specific labels; C1/C2 any G with mode suffix from explicit start events | generic post_score/level_up/use_extra_steps have no proven mode mapping; cross-mode is a separate named path |
| same-level vs cross-level | C4 freeze exact normalized level; C5 exact board label; C3 explicit level1→level2 | numeric adjacency need not equal true progression; board equality need not identify same play instance |
| first vs repeated | fixed first qualifying entry and earliest successors; recurrent entries separate | no cherry-picking later successful entry; no denominator multiplication |
| step vs overall conversion | Nj/N(j−1) vs Nj/N1 on common entry eligibility | stage-specific re-maturity would change populations and invalidate simple comparisons |
| emission ratio vs matched-attempt conversion | independent row totals versus numerator subset of linked unique attempts | existence of start/complete counts cannot establish a funnel |

**Direct sequence scope proposal:** a diagnostic raw-event view uses all eligible O events; a gameplay-relevant view retains all16 G names plus mode switches identifiable by starts. Both retain timestamp groups and multiplicities. Primary candidate paths are indirect; a switch does not invalidate “same-mode endpoints” automatically. A strict no-intervening-mode-switch path is a separate sensitivity with a different eligibility/path predicate. Sessions must not be used to hide transitions across modes.

### Provisional ordering / missingness / episode rules

| Situation | Proposed primary treatment | Required validation / alternative |
| --- | --- | --- |
| identical timestamps across stages | unordered simultaneous bundle; no asserted strict stage transition inside bundle; retain potential-path/ambiguous count separately | profile event-name/parameter combinations; if tie is decisive, bound path counts under possible orders, not lexical order |
| same-stage repeated emissions | first qualifying timestamp counts once at user level; retain multiplicity and original rows | determine payload equality and retries/duplicates; deterministic row hash is not actual order |
| repeated starts before outcome | user path keeps initial entry/deadline; repeat count diagnostic; no automatic new attempt or implicit fail of previous start | compare episode policies only in a later approved reconstruction step; same label may be replayed |
| missing start but outcome present | unmatched outcome bucket; not create an invented start from outcome | quantify previous available history, missing keys and left-boundary proximity |
| start present but outcome absent | unresolved recorded episode/no recorded path after mature W, or censored if follow-up insufficient | not actual failure/abandonment; distinguish no event, invalid label and order ambiguity |
| missing intermediate stage | closed ordered path does not skip it; record bypass/unmatched diagnostic | unordered/skip-stage alternative is another estimand; never fill missing stage by assumption |
| fail / complete / end at same or different times | keep independent flags and timing; conflicting outcomes→ambiguous, no implicit successful end or arbitrary precedence | validate whether fail/complete are exclusive and whether end co-emits; unresolved conflict cannot yield confirmed attempt outcome |
| retry / reset | retain state-change markers; neither automatic attempt start nor terminal outcome | Step2 must inspect surrounding starts/outcomes and parameter continuity |
| level/name missing or conflicting | Unknown/missing/conflict states remain; exclude from same-label primary only with explicit counts | avoid silently dropping1,272 completion rows; complete-case path is a selected population |
| board missing/blank/reused | preserve exact string, classify missing/blank/reuse; board is label only | no board→attempt mapping or normalization of encodings until tested |
| first/last observed events and boundaries | boundary flags; nominal follow-up filtering; outcome-only left-truncation separate | removing only last observed unresolved starts would bias success upwards; source gaps can exist throughout window |

These policies are proposals. Existing timestamp-group session compression preserves weights but loses stage-specific payload/order; do not reuse compressed CSV18 as funnel event input. SQL17 zero negative gaps follow sorting and do not certify original causal event chronology. A strict >30min **inactivity gap** is not a30min maximum conversion window or a gameplay-attempt boundary. A reconstructed O-session diagnostic may later use 15/30/60min sensitivity; do not use G-only sessions for first_open→gameplay because first_open is excluded from G.

## 4. Detailed candidate contracts

The common clock/maturity/repeat/NULL rules in section3 apply explicitly to every card. Windows listed are planning hypotheses, not empirical optima or approved final modeling choices.

### C1 — Acquisition & Activation Funnel

| Field | Proposed contract |
| --- | --- |
| Business question | After a first recorded open, is a later explicit gameplay start recorded within W? True acquisition→installation→activation is a separate business question currently Blocked |
| Analytical grain / target | one first-open entry per exact ID, among IDs with recorded first_open and mature in-window entry; not all installed users |
| Entry event | earliest valid timestamp first_open across full retained history; repeats do not create extra entries |
| Ordered stages | first_open → first later (`level_start` OR `level_start_quickplay`); optional later named completion is a separate extension with mode/label constraints; do not mandate campaign before first_open |
| Numerator / denominator | numerator: eligible first-open IDs with strict later start before t0+W; denominator: all eligible first-open IDs under same W; optional intermediate select_content is not required |
| Candidate window | primary hypothesis24 elapsed hours; sensitivity7days and common7day-mature entry population; no same-day-only assumption |
| Repeated events | first open globally; earliest later start per ID; repeated opens and earlier gameplay flagged, not re-anchored |
| Clock/calendar/maturity | section3 UTC duration + reported entry-date label; late opens censored; earlier retained activity explicitly annotated; unknown prehistory remains |
| Required parameters | valid ID/time/date; mode from start event label; no level/board needed for two-stage recorded-start proxy; attribution would need validated campaign/traffic-source context and links |
| Supporting evidence |4,322 opens/4,319 IDs;3 repeated-open IDs;3,598 IDs have earlier timestamp activity;10,856 observed IDs lack first_open; SQL12/22 and cohort methodology |
| Unresolved assumptions | open emission lifecycle, identity resets, earlier gameplay and entry ordering, capture/window; campaign emissions do not prove prior acquisition touch |
| Feasibility | Requires Validation for recorded-open→start; true acquisition/install conversion Blocked. Does not imply newly installed user activation |

`firebase_campaign` has5,411 rows/2,735 IDs, only33 rows with campaign key; `dynamic_link_first_open`16 rows/16 IDs is not interchangeable with first_open. Neither entry population nor attribution chronology can be inferred from these marginal counts. First-touch is not a substitute:34,128 absolute inversions and pre-window dates remain.

### C2 — Observed Activity to Gameplay Funnel

| Field | Proposed contract |
| --- | --- |
| Business question | Does first recorded presence precede later recorded engagement and gameplay? Separately, what fraction ever has recorded G in the source period? |
| Analytical grain / target | one first-O-timestamp entry per ID; all observed IDs with mature in-window first entry; no E/G entry condition |
| Entry event | earliest timestamp of any retained O event, including technical/background |
| Ordered stages | primary simple O→strictly later G; optional richer path O→strictly later E∖G→strictly later G, where E∖G={select_content,challenge_a_friend,challenge_accepted} |
| Numerator / denominator | Sj nested subsets of eligible O entries; two-stage G IDs/D; three-stage ordered-prefix counts/D and adjacent-prefix counts; never use marginal E/G unique-users ratio for ordered conversion |
| Candidate window |24h hypothesis;7day sensitivity/common maturity; unordered whole-period G/O diagnostic has no elapsed window and is explicitly not a temporal funnel |
| Repeated events | first O fixed; earliest later eligible stages; one event cannot satisfy two sequential stages |
| Clock/calendar/maturity | section3; O may already be G/E at entry. Report entry-already-G separately; strict later G then measures subsequent recorded G, not first activation |
| Required parameters | ID/time/date/event_name and immutable baseline-v1 lists; no level/board for any-G proxy |
| Supporting evidence | SQL17 period IDs O15,175/E12,318/G12,184; events5,700,000/1,979,914/1,874,246; G⊆E⊆O; CSV23 D0 counts not temporal stages |
| Unresolved assumptions | O includes automatic emissions; E contains all G so naive O→E→G can be tautological; no entry-based temporal intersections in retained aggregates |
| Feasibility | Requires Validation ordered; unordered recorded-presence share Feasible as companion diagnostic, not activation/conversion |

Do not drop entry-already-G IDs silently. An alternative closed population first-O-not-G addresses a different question and needs its own denominator/exclusion count. Same-timestamp G cannot establish strict O-before-G. Cross-mode any-G proxy must not be relabelled Normal-mode progression.

### C3 — Level Progression Funnel

| Field | Proposed contract |
| --- | --- |
| Business question | Is a recorded Normal-mode level1 start followed by completion at1 and a later recorded start at2? Not proof of mastering/unlocking levels |
| Analytical grain / target | one first retained level1 start entry per ID; valid normalized level/mode; mature in-window entry; not all game users |
| Entry event | level_start with normalized numeric level=1 |
| Ordered stages | level_start(1) → level_complete(1) → level_start(2); separate diagnostics for level_up and completed_5_levels, not mandatory duplicate-success stages |
| Numerator / denominator | denominator IDs with eligible first start1; stage2 IDs with later same-level completion; stage3 prefix IDs with later start2; one ID once per prefix |
| Candidate window |7days hypothesis;30days sensitivity, common30day-mature population; strict deadline from first start1, not renewed after completion |
| Repeated events | first start1; first later valid completion1/start2; intervening replay may occur, so this is user path not initial-attempt success |
| Clock/calendar/maturity | section3; all-history entry before window check; multi-day paths allowed; later stages may be censored even if first stage observed |
| Required parameters | per-row numeric level extraction and normalized exact integer, event-name mode, ID/time/date; level_name used as consistency diagnostic, not required substitute |
| Supporting evidence | Normal starts level1..30 with100% key coverage; completion level96.257282%; level_up and milestone inventory; retry max31 and post_score zero levels caution against global mapping |
| Unresolved assumptions | level1/2 represent sequential progression, mapping invariant across app versions/time, unlock/replay semantics, joint key availability, whether completion is success |
| Feasibility | Requires Validation for recorded named-level sequence; actual player-progression/learning claim unverified. Missing validated level mapping may force Blocked |

General `L→L+1` or1→5 analysis is not implemented. Do not assume gaps imply skipped levels or failure; do not bridge Quickplay board to Normal level through post_score.level=0. completed_5_levels is a milestone emission, not five completions or proof of a complete retained five-level history.

### C4 — Normal Mode Gameplay Funnel

| Field | Proposed contract |
| --- | --- |
| Business question | Among first recorded Normal starters, is a later same-level completion emission observed within W? |
| Analytical grain / target | one first Normal start per ID; freeze normalized level L from that start; report by entry level. Key=(ID,entry mode), not unique attempt |
| Entry event | earliest level_start; do not skip first missing/invalid label to manufacture a later clean entry; classify it Unknown/excluded from same-level primary |
| Ordered stages | level_start(L) → level_complete(L); end/fail/retry/reset are parallel timing/context diagnostics, not required linear success stages |
| Numerator / denominator | D=IDs with eligible first start and valid level L; numerator subset with strict later complete(L) within W, even if a replay intervenes; publish excluded-label denominator and broad any-level sensitivity separately |
| Candidate window |30min elapsed hypothesis;2h/24h sensitivities and common24h maturity; not borrowed from gap-timeout session definition |
| Repeated events | first-start denominator once; later starts retained as repeat diagnostics; do not infer new attempts or assign every completion to latest start automatically |
| Clock/calendar/maturity | section3; same-mode endpoints; primary indirect path allows intervening other events; no-switch/session-contained variants are distinct sensitivities |
| Required parameters | level, ID/time/date, mode by event name; level_name consistency only; no verified attempt link |
| Supporting evidence |74,417 starts/4,774 IDs;33,986 completions/3,658 IDs; incomplete completion labels; multiple other outcome/action emissions |
| Unresolved assumptions | same numeric level denotes same content; completion meaning; repeated play and event matching; selection from complete-case labels |
| Feasibility | Requires Validation user-level same-label recorded path; attempt conversion Blocked |

### C5 — Quickplay Gameplay Funnel

| Field | Proposed contract |
| --- | --- |
| Business question | Among first recorded Quickplay starters, is a later completion emission with the same exact board label recorded within W? |
| Analytical grain / target | one first Quickplay start per ID, board B fixed; report by label diagnostics, avoid exporting opaque IDs/boards unnecessarily |
| Entry event | earliest level_start_quickplay; missing/blank board becomes Unknown and excluded/flagged, not replaced by a later clean start |
| Ordered stages | level_start_quickplay(B) → level_complete_quickplay(B); end/fail/retry/reset Quickplay are diagnostic branches |
| Numerator / denominator | D=eligible first-start IDs with usable B; numerator subset with later same-B completion; label equality neither one-to-one assignment nor same-attempt proof |
| Candidate window |30min elapsed hypothesis;2h/24h sensitivities/common maturity as C4 |
| Repeated events | fixed initial B; repeated board starts counted separately as diagnostics; do not treat board recurrence as same or new attempt by default |
| Clock/calendar/maturity | section3, timestamp ordering; same-mode endpoints, no calendar splitting; optional no-switch/session-contained sensitivities require explicit definitions |
| Required parameters | board STRING plus ID/time/date; blankness/cardinality/reuse/encoding not yet profiled; no numeric level needed; no inferred board→level map |
| Supporting evidence |523,430 starts/10,166 IDs;191,088 completions/5,676 IDs; all6 Quickplay event types have100% board-key/string-slot coverage |
| Unresolved assumptions | board meaning/stability/collision/reuse across users/time, multiple games with same board, whether recorded completion is unique success |
| Feasibility | Requires Validation for ID-level same-board-label sequence; attempt conversion Blocked even though board coverage=100% |

### C6 — Gameplay Attempt Outcome Analysis

| Field | Proposed contract |
| --- | --- |
| Business question | What share of valid started play episodes reaches a confirmed terminal outcome, and how are outcomes distributed? This is a branching analysis, not a single linear funnel |
| Analytical grain / target | one verified attempt in a named mode/content with unique start and mature follow-up; such entities are not currently available |
| Entry event | candidate level_start or level_start_quickplay; repeated starts/retry/reset are not automatically additional attempts |
| Ordered stages | start → first linked terminal outcome under validated state machine; candidate complete/fail branches; end/reset only terminal if independently established; conflicting/co-emitted outcomes unresolved |
| Numerator / denominator | eligible distinct attempts D; Ncomplete/Nfail/other terminal each disjoint only after exclusive classification; unmatched starts and ambiguous outcomes explicitly separate; no complete/start event-count substitution |
| Candidate window | diagnostic caps30min/2h/24h plus session-contained15/30/60min gap sensitivity; no duration or gap defines true attempt identity without validation |
| Repeated events | preserve rows; require one-start/one-attempt and at-most-one terminal assignment; multiple emissions of same outcome may be co-emissions, retries or duplicates |
| Clock/calendar/maturity | section3 plus left-truncated outcome-only episodes and unresolved last episode; censored attempt denominator must not depend on observed success |
| Required parameters | validated attempt ID or independently supported reconstructable start/content/mode/state linkage; level/board alone insufficient; time/session/screen alone insufficient |
| Supporting evidence | start/end/complete/fail/retry/reset counts and parameter coverage support investigation only; no attempt/session key among observed52 parameters |
| Unresolved assumptions | boundaries, exclusivity, terminal meanings, replays, hidden/missing events, concurrency, tie order, one-to-one assignment; source sampling cannot be repaired by heuristic matching |
| Feasibility | Blocked now. Step2 may support a bounded inferred recorded-episode proxy, not certify true attempts without semantic evidence |

For any future classifiable-attempt subset, publish all-start diagnostics, exclusions and ambiguous share beside its denominator. Do not claim that a high matched rate among selected clean episodes describes all observed starts or true application attempts.

### C7 — Retry & Recovery Funnel

| Field | Proposed contract |
| --- | --- |
| Business question | Following an identified failed play episode, is retry followed by a new play episode and eventual validated success on the same content? |
| Analytical grain / target | one failed attempt/recovery episode per mode/content; avoid counting each retry click as an independent failure or recovery opportunity |
| Entry event | linked level_fail or level_fail_quickplay in a valid attempt; no start-derived failure inferred from missing completion |
| Ordered stages | failure → matching retry marker → later confirmed start → linked completion of recovery episode; reset and use_extra_steps are optional context branches, not required steps |
| Numerator / denominator | overall recovered episodes / eligible failed episodes; step retrying/failed, restarting/retrying, successful/restarted all use nested prefix entities and same follow-up. Repeated failure/retry cycles need explicit episode stop rule |
| Candidate window |30min hypothesis;2h/24h sensitivity from failure timestamp; all stages share that deadline. Initially use only first eligible failure episode per ID/mode if eventual episode identity is supported |
| Repeated events | do not equate retries to attempts; multiple retries inside episode become counts/state markers; dedup and recursion not invented |
| Clock/calendar/maturity | section3 anchored at failure; valid prior attempt context required; no failure-eligible denominator selected only because a later retry/completion exists |
| Required parameters | validated mode/content identity, link fail↔attempt↔retry↔subsequent start/outcome, ID/time/date; use_extra_steps lacks explicit level/board and cannot attach on proximity alone |
| Supporting evidence | Normal retry43,345 versus fail17,353; Quickplay retry29,939 versus fail137,035; these marginal imbalances do not establish sequence or contradiction |
| Unresolved assumptions | retry event emission timing, whether restart is implicit, reset relation, multiple failure cycles, same board across replays, missing fail/start observations |
| Feasibility | Blocked for attempt recovery; weaker ID-level first recorded fail→later retry→later start→later completion with same label Requires Validation and would not be recovery probability |

## 5. Event semantics assessment

Normal denotes the unsuffixed start/end/complete/fail/retry/reset event family; Quickplay denotes its `_quickplay` counterpart. This is an explicit event-label classification, not an independently verified application-mode contract. Generic post_score/level_up/use_extra_steps/completed_5_levels remain mode-unknown until mapped.

Подтверждённое ниже означает observed label/aggregate/payload evidence. Предполагаемая бизнес-семантика требует instrumentation documentation, domain confirmation или дополнительной sequence evidence; даже sequence correlation не доказывает значение события.

| Event | Confirmed recorded properties | Semantic hypothesis / what remains unconfirmed |
| --- | --- | --- |
| `first_open` | 4,322 records /4,319 IDs /109 reported days | First-open/lifecycle marker candidate; not verified acquisition or installation. Repeats and prior activity documented; earlier G may exist and must be measured. |
| `level_start` | 74,417 records /4,774 IDs /114 reported days | Normal start candidate; level key100%, numeric I/D. Not necessarily one unique attempt per emission. |
| `level_end` | 54,582 records /4,378 IDs /114 reported days | Normal end candidate; level100%, zeros present. Not automatically successful completion; may co-emit with complete/fail or represent another endpoint. |
| `level_complete` | 33,986 records /3,658 IDs /114 reported days | Normal completion-label candidate; level32714/33986. Not proven unique successful attempt, not proven exclusive of fail/end. |
| `level_fail` | 17,353 records /2,379 IDs /114 reported days | Normal failure-label candidate; level100%, zeros present. Terminal/attempt state and retry linkage unresolved. |
| `level_retry` | 43,345 records /3,528 IDs /114 reported days | Normal retry-action candidate; numeric level reaches31. Not automatically new attempt, not proven preceded by fail. |
| `level_reset` | 8,535 records /1,806 IDs /114 reported days | Normal reset-action/state candidate. Not automatically terminal failure/outcome or new start. |
| `level_up` | 35,666 records /3,898 IDs /114 reported days | Progression-label candidate; level1..30. Could overlap completion; not another distinct successful attempt. |
| `level_start_quickplay` | 523,430 records /10,166 IDs /114 reported days | Quickplay start candidate; board STRING100%. Board not validated attempt ID; repeated same board can be replay/collision. |
| `level_end_quickplay` | 349,729 records /8,168 IDs /114 reported days | Quickplay end candidate; board100%. Success/terminal/co-emission semantics unresolved. |
| `level_complete_quickplay` | 191,088 records /5,676 IDs /114 reported days | Quickplay completion-label candidate; board/value100%. No unique success/attempt linkage established. |
| `level_fail_quickplay` | 137,035 records /6,343 IDs /114 reported days | Quickplay fail-label candidate; board100%. Not automatically a uniquely identified failed attempt. |
| `level_retry_quickplay` | 29,939 records /2,940 IDs /114 reported days | Quickplay retry marker; board100%. Not automatically a new attempt or one-to-one response to fail. |
| `level_reset_quickplay` | 122,278 records /3,517 IDs /114 reported days | Quickplay reset marker; board100%. Does not itself establish a terminal result or next attempt. |
| `post_score` | 242,051 records /8,580 IDs /114 reported days | Score-posting candidate; level/score100%, time144753/242051 allzero. No explicit board or validated mode link; score is not a proven success/duration/unique result. |
| `use_extra_steps` | 8,945 records /1,884 IDs /114 reported days | Extra-step/economy-context candidate; item_name/value/virtual_currency_name100%, no level/board keys observed. No inferred cash payment, success or automatic attempt assignment. |
| `completed_5_levels` | 1,867 records /1,597 IDs /114 reported days | Milestone candidate; level/value/name100%, level always5. Not five additional completions, not evidence that five starts/completions were retained. |

No `level_up_quickplay`, `post_score_quickplay`, `use_extra_steps_quickplay` or `completed_5_levels_quickplay` label occurs in the37-label inventory. This is absence in retained evidence, not proof the application cannot emit such events. Do not duplicate generic events into both modes or infer their mode solely from adjacency. `level_complete` and `level_fail` are alternative candidate branches, not mandatory successive funnel stages. `level_end` must not be equated to success; retry/reset/milestone counts remain separate.

## 6. Parameter feasibility assessment

Coverage means **key present on source rows of that named event**, not usable-value coverage, uniqueness or joint availability. SQL13 found no empty parameter arrays, repeated keys, all-NULL values or multiple populated slots in this snapshot. Across events/rows a key can still use different storage slots. Whole-period key-presence does not test blank strings, placeholder board encodings or exact floating IDs. Raw extraction must retain `(event_name,key,storage_type)`.

| Parameter / field | Existing coverage / types / anomalies | Proposed analytical use and status |
| --- | --- | --- |
| level | I/D numeric across Normal events and post_score; start/end/fail/retry/reset/up100%, complete96.257282%; zeros and31 described below | Requires Validation as normalized content label; finite exactly integral in-range numeric can map to integer only with explicit exactness check. Not attempt ID |
| level_name | STRING, incomplete event-specific coverage; no distinct values/mapping table | Requires Validation as descriptive label/consistency check; no assumed bijection to level; missing name must not erase a valid numeric label silently |
| board | STRING100% on6 Quickplay event types and both challenge labels; values/cardinality/blankness/reuse not exported | Requires Validation as exact board label; Blocked as unique attempt ID until evidence; challenges do not establish acquisition/gameplay linkage |
| score | post_score242051/242051: INT64 23944, DOUBLE218107;0..21,61,757 zeros; no numeric anomalies in investigated slots | Feasible retained typed numeric summaries; Requires Validation performance/success semantics; no matching identifier or outcome flag |
| firebase_screen_id | numeric I/D depending event, incomplete coverage; identifiers not included in SQL14 numeric audit | Requires Validation even for exact identity mapping; not session ID or attempt ID; DOUBLE precision/range and cardinalities need new checks |
| event_timestamp | INT64 top-level;5.7m valid positive representable microseconds; UTC extrema/date offsets; same-time events exist | Feasible duration clock conditional on source; sequence order Requires Validation, ties unknown; timestamp alone not event PK or causal ordering guarantee |
| event_date | STRING top-level, all5.7m validYYYYMMDD and suffix-consistent; reported timezone unknown | Feasible reported-date grouping; not within-day order or assumed UTC. Preserve separate UTC date and duration eligibility |
| user_pseudo_id | STRING,15,175 IDs; no NULL/blank; user_id completeness/linkage unprofiled | Feasible exact recorded-ID grouping; identity/person/install stability Requires Validation; never merge/trim nonblank IDs |

### Event-specific level / name / board / score coverage and storage

S=STRING, I=INT64, F=FLOAT slot, D=DOUBLE slot. Counts are key-bearing events / all events of type. This table is generated from CSV13 locally; absent event/key pairs are not filled with zero-valued labels.

| Event | Key | With key / source rows | Coverage % | S | I | F | D |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `completed_5_levels` | `level` | 1867 /1867 | 100.000000 | 0 | 0 | 0 | 1867 |
| `completed_5_levels` | `level_name` | 1867 /1867 | 100.000000 | 1867 | 0 | 0 | 0 |
| `level_complete` | `level` | 32714 /33986 | 96.257282 | 0 | 0 | 0 | 32714 |
| `level_complete` | `level_name` | 32709 /33986 | 96.242570 | 32709 | 0 | 0 | 0 |
| `level_complete_quickplay` | `board` | 191088 /191088 | 100.000000 | 191088 | 0 | 0 | 0 |
| `level_end` | `level` | 54582 /54582 | 100.000000 | 0 | 6511 | 0 | 48071 |
| `level_end` | `level_name` | 48071 /54582 | 88.071159 | 48071 | 0 | 0 | 0 |
| `level_end_quickplay` | `board` | 349729 /349729 | 100.000000 | 349729 | 0 | 0 | 0 |
| `level_fail` | `level` | 17353 /17353 | 100.000000 | 0 | 1989 | 0 | 15364 |
| `level_fail` | `level_name` | 15364 /17353 | 88.538005 | 15364 | 0 | 0 | 0 |
| `level_fail_quickplay` | `board` | 137035 /137035 | 100.000000 | 137035 | 0 | 0 | 0 |
| `level_reset` | `level` | 8535 /8535 | 100.000000 | 0 | 1059 | 0 | 7476 |
| `level_reset` | `level_name` | 7476 /8535 | 87.592267 | 7476 | 0 | 0 | 0 |
| `level_reset_quickplay` | `board` | 122278 /122278 | 100.000000 | 122278 | 0 | 0 | 0 |
| `level_retry` | `level` | 43345 /43345 | 100.000000 | 0 | 3006 | 0 | 40339 |
| `level_retry` | `level_name` | 40339 /43345 | 93.064944 | 40339 | 0 | 0 | 0 |
| `level_retry_quickplay` | `board` | 29939 /29939 | 100.000000 | 29939 | 0 | 0 | 0 |
| `level_start` | `level` | 74417 /74417 | 100.000000 | 0 | 8750 | 0 | 65667 |
| `level_start` | `level_name` | 65667 /74417 | 88.241934 | 65667 | 0 | 0 | 0 |
| `level_start_quickplay` | `board` | 523430 /523430 | 100.000000 | 523430 | 0 | 0 | 0 |
| `level_up` | `level` | 35666 /35666 | 100.000000 | 0 | 2957 | 0 | 32709 |
| `level_up` | `level_name` | 32709 /35666 | 91.709191 | 32709 | 0 | 0 | 0 |
| `post_score` | `level` | 242051 /242051 | 100.000000 | 0 | 23944 | 0 | 218107 |
| `post_score` | `level_name` | 218107 /242051 | 90.107870 | 218107 | 0 | 0 | 0 |
| `post_score` | `score` | 242051 /242051 | 100.000000 | 0 | 23944 | 0 | 218107 |

### firebase_screen_id coverage on candidate events

| Event | With key / source rows | Coverage % | INT64 | DOUBLE |
| --- | ---: | ---: | ---: | ---: |
| `completed_5_levels` | 1848 /1867 | 98.982325 | 40 | 1808 |
| `first_open` | 581 /4322 | 13.442851 | 581 | 0 |
| `level_complete` | 33500 /33986 | 98.569999 | 1796 | 31704 |
| `level_complete_quickplay` | 187186 /191088 | 97.958009 | 187186 | 0 |
| `level_end` | 48166 /54582 | 88.245209 | 13687 | 34479 |
| `level_end_quickplay` | 314684 /349729 | 89.979384 | 314684 | 0 |
| `level_fail` | 10304 /17353 | 59.378782 | 7528 | 2776 |
| `level_fail_quickplay` | 102866 /137035 | 75.065494 | 102866 | 0 |
| `level_reset` | 8492 /8535 | 99.496192 | 1206 | 7286 |
| `level_reset_quickplay` | 121392 /122278 | 99.275422 | 121392 | 0 |
| `level_retry` | 42452 /43345 | 97.939785 | 3542 | 38910 |
| `level_retry_quickplay` | 29045 /29939 | 97.013928 | 29045 | 0 |
| `level_start` | 73654 /74417 | 98.974697 | 42192 | 31462 |
| `level_start_quickplay` | 513759 /523430 | 98.152379 | 513759 | 0 |
| `level_up` | 35284 /35666 | 98.928952 | 3580 | 31704 |
| `post_score` | 230825 /242051 | 95.362134 | 30411 | 200414 |
| `use_extra_steps` | 8874 /8945 | 99.206260 | 6270 | 2604 |

### Numeric quality and limits of marginal coverage

| Evidence | Existing observation | Rule for future work |
| --- | --- | --- |
| Normal start.level |74,417 values,1..30; I8750/D65667; no zero/fraction/negative/NaN/Inf | normalize only after retaining type and exactness; do not generalize to other keys |
| Normal complete.level |32,714 DOUBLE values1..30;1,272 missing key | retain missing-label diagnostic; do not set missing level to0 or infer from nearest start |
| Normal complete.level_name |32,709 strings;1,277 missing | five-count difference from level coverage is a marginal difference; exact joint missing rows not available |
| Normal end/fail.level | both have143 zero values across I/D slots; range0..30 | zeros have unknown meaning; flag, no automatic invalidation/remapping |
| Normal retry.level |43,345 I/D values1..31; starts max30 |31 is diagnostic, not automatically error or a new unlocked level |
| level_up.level |35,666 I/D values1..30 | mapping to completed/next level and emission timing unknown |
| completed_5_levels.level |1,867 DOUBLE values all5 | milestone metadata is not observed five-attempt history |
| post_score.level |242,051 values0..30;206,387 zeros | no assumption zero=Quickplay or successful Normal level; no mode/board bridge |
| post_score.score |242,051 I/D values0..21;61,757 zeros | no success threshold or units inferred; score0 can be valid/placeholder, unresolved |
| post_score.time |144,753 numeric values, allzero;97,298 absent | Blocked for attempt duration; timestamps give inter-event elapsed time, not true play time |

SQL14 covers five numeric keys (`engagement_time_msec`,level,score,time,value) and only numeric slots. It does **not** validate board/level_name string contents, firebase_screen_id precision, parameter co-occurrence or user/content relationships. Parameter absence, NULL slot, empty string and numeric0 remain different states. Normal completion level and value each have32714 present rows; equality of marginal counts does not independently prove they are absent on the same1,272 source rows. Preserve F19 historical wording, but Step2 must verify joint missingness before using that row-level interpretation. The5-row level/name count difference likewise does not prove which specific records differ.

## 7. Existing aggregate diagnostics — no funnel conversion

### Event counts and marginal distinct IDs

Counts in section5 come from CSV05. The same ID may occur in multiple event categories and modes. Do not sum those marginal ID counts into a period audience or subtract them to calculate exact stage drop-off.

### Locally calculated emission ratios

Each value below is100×recorded numerator event rows/recorded denominator event rows over the full retained source period. Same-mode counts are used, but no row-level matching, order, horizon maturity or membership is imposed. These are **descriptive event emission ratios**, never user conversion or attempt conversion. Ratios may exceed100% without violating probability bounds because they are not probabilities.

| Mode | Numerator event | Denominator event | Numerator rows | Denominator rows | Emission ratio % |
| --- | --- | --- | ---: | ---: | ---: |
| Normal | `level_complete` | `level_start` | 33986 | 74417 | 45.669672 |
| Normal | `level_end` | `level_start` | 54582 | 74417 | 73.346144 |
| Normal | `level_fail` | `level_start` | 17353 | 74417 | 23.318597 |
| Normal | `level_retry` | `level_start` | 43345 | 74417 | 58.246100 |
| Normal | `level_reset` | `level_start` | 8535 | 74417 | 11.469154 |
| Normal | `level_retry` | `level_fail` | 43345 | 17353 | 249.783899 |
| Quickplay | `level_complete_quickplay` | `level_start_quickplay` | 191088 | 523430 | 36.506887 |
| Quickplay | `level_end_quickplay` | `level_start_quickplay` | 349729 | 523430 | 66.814856 |
| Quickplay | `level_fail_quickplay` | `level_start_quickplay` | 137035 | 523430 | 26.180196 |
| Quickplay | `level_retry_quickplay` | `level_start_quickplay` | 29939 | 523430 | 5.719772 |
| Quickplay | `level_reset_quickplay` | `level_start_quickplay` | 122278 | 523430 | 23.360908 |
| Quickplay | `level_retry_quickplay` | `level_fail_quickplay` | 29939 | 137035 | 21.847703 |

`end` is not demonstrably the union of complete and fail: Normal end54,582 versus complete+fail51,339; Quickplay end349,729 versus328,123. These arithmetic contrasts do not measure unmatched ends or missing outcomes: records can overlap/co-emit, occur on different IDs/episodes and be selectively captured. Normal retry/fail ratio >100% is not multiple recoveries per unique failed attempt.

### Feasible unordered companion diagnostic

SQL17 records Gameplay12,184 IDs among Observed15,175 IDs; G⊆O by the retained activity contract. Their whole-period recorded-presence share is **80.289951%**. Engagement12,318 is another overlapping subset. This share has no entry-based clock, order, campaign/first_open requirement or mature conversion window. It is not O→G activation or funnel conversion. CSV23 D0 E/G counts11,374/11,220 describe entry-date coverage, not intermediate stages or that same period-distinct G set.

### Reproducible local arithmetic

The script below reads retained aggregates only and reproduces ratios and relevant metadata; it creates no SQL or CSV and imports no cloud client. Integer count assertions are reconciliation checks, not tests of gameplay semantics.

```python
import csv
from pathlib import Path
base = Path('data/processed/phase2')
def read(prefix):
    return list(csv.DictReader(next(base.glob(prefix + '_*')).open()))
inventory = {r['event_name']: r for r in read('05')}
assert len(inventory) == 37
assert sum(int(r['event_count']) for r in inventory.values()) == 5_700_000
coverage = [r for r in read('13') if r['row_type'] == 'parameter']
assert len(coverage) == 205
assert len({r['parameter_key'] for r in coverage}) == 52
for r in coverage:
    assert int(r['total_source_events']) == int(inventory[r['event_name']]['event_count'])
for mode, suffix in [('Normal', ''), ('Quickplay', '_quickplay')]:
    for numerator, denominator in [
        ('level_complete','level_start'), ('level_end','level_start'),
        ('level_fail','level_start'), ('level_retry','level_start'),
        ('level_reset','level_start'), ('level_retry','level_fail')]:
        a, b = numerator + suffix, denominator + suffix
        n = int(inventory[a]['event_count'])
        d = int(inventory[b]['event_count'])
        print(mode, a, b, n, d, None if d == 0 else 100 * n / d)
streams = {r['activity_definition']: r for r in read('17')}
print('unordered recorded G/O share, %',
      100 * int(streams['Gameplay']['unique_users']) /
      int(streams['Observed']['unique_users']))
```

## 8. Proposed Step 2 — Event Sequence & Parameter Validation

**Plan only. Step2 not started; SQL27 not created.** Raw sequence checks cannot be performed from the existing event/key/day aggregates. BigQuery items below require separate future authorization under the existing execution controls; this document does not authorize requests or Dry Runs. Some semantic gates require instrumentation/domain evidence even after sequence SQL.

### Validation work packages and expected outputs

| ID | Necessary check | Expected analytical output / grain | Local now? / additional source | Decision use |
| --- | --- | --- | --- | --- |
| V01 | reconcile source eligibility, ID/time/date/name validity and per-mode event totals before parameter expansion | aggregate source receipt, event×mode counts and exclusions; compare CSV05/09/10/17 exactly for compatible scope | existing totals locally; new event-level extraction BigQuery | no join-induced event multiplication or silent loss |
| V02 | per event/key/type coverage including blank strings, joint key presence, multi-slot/repeated-key, numeric integrality/range | event×key×type quality table, joint level/name/value states, daily/type changes | marginals locally; joint/value/daily checks BigQuery | assess complete-case bias; validate1,272 missing interpretation without assuming overlap |
| V03 | normalized level↔level_name mapping,0/31 contexts, transitions/jumps/regressions; across event/mode/date/app version if usable | mapping multiplicity histograms, level transition counts, missing/conflicting-label counts, version strata with coverage | numeric ranges locally; actual mapping/transitions BigQuery | stable content mapping or block level progression/matching |
| V04 | board value usability, length/format, distinctness per ID and globally, repeated starts and re-use across dates/users/modes | aggregate cardinality/reuse/collision diagnostics; no raw board dump | STRING presence locally; value checks BigQuery | board usable as label only unless evidence supports stronger identity; many-to-one board→attempt explicitly allowed |
| V05 | firebase_screen_id storage/range/exactness, reuse across starts/outcomes/screens, relation to source session_start and reconstructed O sessions | per-event I/D quality; screen/session/episode multiplicities and unknowns | presence/type locally; identity/value checks BigQuery; semantics external | reject screen ID as session/attempt identifier without validated contract |
| V06 | same-ID timestamp bundles with stage/mode/content combinations; candidate repeated tuples with parameter-aware payload equality | tie-pattern counts, mixed-stage/tied start-outcome counts, identical/conflicting-payload repeated candidates |207 groups and zero-gap counts locally; payload/group checks BigQuery | quantify strict-order uncertainty; no lexical tie-break pretending real sequence |
| V07 | observed next-event and next-relevant-event transitions by mode/content; direct vs indirect; cross-mode switches | event-pair transition matrix with counts/IDs, same/different/unknown label, tie category; elapsed-time summaries split by path | no sequence locally; BigQuery | select supported recorded-path rules; context prevents outcome misattribution |
| V08 | Normal/Quickplay start↔complete/fail/end co-emissions, repeated starts, outcomes before/without start, multiple outcomes | aggregate ordered-pattern counts; outcome overlap/time-offset tables; unmatched/ambiguous start/outcome counts by mode | marginal counts locally; BigQuery plus event-contract/domain evidence | determine terminal meaning and whether branches are exclusive or co-emitted |
| V09 | fail↔retry↔reset↔start↔outcome patterns, same-label/cross-label and extra-step/post_score timing | retry/reset pattern distributions; repeated cycles; generic-event mode/content-link ambiguity; no assumed recovery metric | no chronology locally; BigQuery plus semantics evidence | decide whether retry starts an episode, reset is terminal, generic markers can attach |
| V10 | earliest first_open versus earlier O/E/G/start; campaign/dynamic-link chronology and first-touch context | aggregate first-open eligibility, repeated/missing/earlier-G counts, lag distributions and mature entry counts | prior open/O diagnostics locally; joint first-open→G/campaign BigQuery; acquisition evidence external | user-open activation feasibility; no inferred installation ground truth |
| V11 | window eligibility / boundary censoring for every candidate and W; no midnight reset; first-entry-before-window cases | horizon-specific and common-largest-W eligible counts; boundary exclusions, immature and unknown-label populations; strict/edge UTC separate | clocks/ranges locally; candidate entry counts BigQuery | denominator independent of observed success; no outcome-conditioned maturity |
| V12 | membership conservation and proposed matching invariants before any reconstruction | proposed state-transition acceptance checklist, candidate single/multiple-match histograms, at-most-one-use violations; bounded inferred-episode feasibility report | cannot check memberships locally; BigQuery; reference rules can be modeled synthetically in future Step2 | decide whether a later reconstruction step is justified; Step2 does not by itself approve production attempt conversion |
| V13 | independent semantic review of event contracts and sampling/obfuscation caveats | written mapping of start/complete/fail/end/retry/reset, required keys, mode/level identity and known capture behavior; unresolved assumptions list | original instrumentation/product documentation or domain confirmation; BigQuery alone insufficient | semantic gate remains open if no authoritative explanation is available |

All BigQuery outputs should be aggregate-only, bounded to retained source dates and required columns, with unknown/ambiguous cases preserved. Do not export individual user IDs, raw boards or detailed personal event histories as a default. Future query shape must preserve original rows before event-parameter extraction; per-event counts and unique-ID unions must not be inferred by summing event-specific distinct IDs. Required schema-variant fields must be projected safely if not present on all tables.

### Required Step2 output contract

Proposed deliverables (not created): event/key/type and joint-quality tables; timestamp/tie/payload diagnostics; mode/content transition and elapsed-time summaries; outcome-overlap and retry/reset patterns; per-candidate mature-entry/exclusion table; decision memo with Feasible/Requires Validation/Blocked per exact estimand. Each aggregate table needs grain/key, numerator/denominator units, NULL/zero, window/calendar and event-set version. No conversion chart or bottleneck conclusion is expected merely from completing diagnostics.

Suggested feasibility-summary grain: candidate × mode × content-rule × window × order/tie-policy × calendar/window-policy × population-scenario; include source entries, eligible entries, immature, missing-label, tie-ambiguous, unmatched and multi-match categories. Distinguish overlapping flags from mutually exclusive exclusion waterfalls; subtraction only follows an explicitly ordered exclusive rule. Window quantiles measure observed inter-event lags, not true attempt durations; avoid estimating timeout only from successfully matched paths.

### Decision gates for later attempt reconstruction

1. **Identity/content gate:** either a validated explicit attempt key with known scope/reuse, or a separately documented uniquely attributable recorded-episode rule. ID+mode+level/board+timestamp is only a hypothesis. Mode/content continuity and precision must be demonstrable; generic events with unknown mode stay unassigned.
2. **Ordering gate:** all used transitions have explicit order or an acknowledged ambiguity class; no invented event sequence from tied timestamps, lexical event names or row hashes. Bundles/payload equality are quantified. Sorting removes negative gaps by construction and is not sufficient evidence.
3. **Start/boundary gate:** every classified episode has one defensible start; repeated starts, missing context, cross-mode/level transitions, unmatched outcomes and overlapping candidate starts are quantified. One outcome cannot be consumed by several attempts. Heuristic “nearest start” matching alone does not pass.
4. **Outcome gate:** semantic meaning and terminal/exclusive rules for end/fail/complete/reset must be supported independently; co-emissions cannot be counted as several attempts. Retry not automatically new attempt. Unresolved conflicting terminal evidence excludes a record from confirmed outcome categories with disclosed selection.
5. **Follow-up gate:** fixed elapsed-window maturity and boundary policy are independent of observed outcome; no filling censored entries as failures or selecting only observed successful paths. Left truncation and incomplete sample capture remain in the interpretation.
6. **Robustness/conservation gate:** exact compatible integer totals reconcile; event/key expansion preserves counts; every eligible object belongs to declared resolved/ambiguous/unmatched/censored categories or documented overlapping flags. Window15/30/60 gap diagnostics and30min/2h/24h elapsed caps are different axes; report sensitivity without selecting the most favorable result.
7. **Interpretation gate:** absent semantic/identity ground truth, a stable heuristic may at most justify **inferred recorded episodes — Requires Validation**. It cannot certify true attempt conversion, installation activation or actual abandonment. If ambiguity cannot be isolated without changing the question, retain Blocked.

No numerical “acceptable ambiguity” percentage is invented here. Step2 should report prevalence and sensitivity; before a primary attempt KPI, the domain owner must justify the tolerance or every included episode must satisfy an unambiguous supported rule. Large clean-subset coverage is useful but cannot prove truth or remove selection bias. Zero tolerance for reusing an outcome across confirmed attempts and for unlabelled unknowns follows the proposed construction, not a claim that data already satisfy it.

### Planned reference cases for Step2 (not executed here)

Strict increasing stages; same-time start/outcome bundle; duplicate identical start versus conflicting payload; fail then retry with no new start; reset with later completion; repeated same-board starts; content switch/mode switch; completion without start; two terminal labels for one start; missing level/blank board; first entry outside eligibility followed by later entry inside; exact window endpoint; mature unresolved vs immature; two possible starts for one outcome; outcome at different reported date with valid UTC order; empty denominator; generic post_score with unknown mode. These are an implementation validation plan, not new empirical results or Step2 execution.

## 9. Unresolved questions and analytical limitations

- What exactly triggers each event and which events co-emit for one state change? Does complete/fail/end mean a terminal attempt result? Retry/reset event timing and lifecycle need an actual contract.
- Are level numbers/level_name stable content identifiers, labels for current/next level, version-dependent or obfuscated? What are level0 and retry31? Does level_up describe completed or next level? Is board reusable, procedural, shared or a placeholder? These are unresolved hypotheses, not suspected errors to auto-correct.
- Does post_score cover both modes and can it ever attach uniquely? Why are most post_score.level values0 and all populated time values0? No causal explanation follows from counts. Can extra-step usage attach without content keys? Nearest-time proximity alone is insufficient.
- Which timestamp ties are co-emissions, same-microsecond events or duplicate candidates? Are late/clock-shifted events present? `event_previous_timestamp`, bundle sequence and server offset are possible diagnostic fields, not validated ordering substitutes; some fields exist only94/114 tables and their units/semantics must be checked first.
- Unknown selection mechanism, exactly50,000 recorded rows/day, obfuscation and incomplete capture can omit any stage. Complete table dates and mature windows do not guarantee complete observations or MAR missingness. No population extrapolation, confidence interval from assumed random sampling, or causal product conclusion is justified.
- Identity resets/cross-device behavior can split/merge histories; first_open and first_touch are not confirmed installations; earlier activity and left truncation remain. First recorded starts/failures are not first lifetime play or failure. Right censoring is distinct from no recorded outcome.
- Same-mode endpoint matching can include cross-mode detours; same-label endpoints can include repeated play. Direct/indirect and recurrent/first-only results answer different questions. Session conventions from Phase2.5 cannot identify attempts.
- Complete-case matching selects on parameter availability; malformed/missing labels and ambiguity must remain visible. Marginal key/ID/event counts cannot validate joint missingness, ordered membership, outcome exclusivity or assignment uniqueness.
- No qualifying recorded later stage is not demonstrated abandonment, churn, failure or product friction. Bottleneck claims require validated paths and measurement semantics; descriptive ratios are not conversion probabilities.

## 10. Step1 completion and execution receipt

Created this methodology; updated [metric definitions](phase2_metric_definitions.md), [progress](phase2_progress.md) and [product report](../reports/phase2_product_analytics_report.md). F01–F55 preserved; no new finding added. Phase2.6 completion and its results unchanged. Existing SQL/CSV remain immutable; Phase1 not reread or changed.

**BigQuery SELECT=0; Dry Runs=0; bytes processed=0.** No cloud clients, SQL27, infrastructure/dependency/cloud/billing changes, PowerBI files, commit/push or Step2 execution. Only local aggregate arithmetic was performed. Phase2.7 remains In Progress; Step1 methodology Completed, all ordered-funnel measurements remain uncomputed. Stop after final report.


### Documentation verification

Delivered local arithmetic block executed successfully:12 emission ratios reproduced from CSV05; G/O80.289951% from compatible CSV17 counts. All205 CSV13 event/key denominators reconcile to CSV05 event totals;37 labels/52 keys retained. Source SQL/CSV fingerprints unchanged; all55 finding blocks F01–F55 match the pre-Step1 report verbatim; all relative file links in the four deliverables resolve; git diff --check passes. These are local arithmetic/document checks, not Step2 event-sequence or empirical semantic validation. HEAD remains513ac7c; no commit performed.


## Step 2A preparation — Joint Parameter Coverage & Level Identity (2026-12-08)

[SQL27](../sql/phase2/27_level_identity.sql) prepared; [full preparation note](phase2_level_identity_preparation.md) specifies extraction, technical normalization, output schemas, synthetic checks, reconciliation and Dry Run receipt. **No empirical joint/mapping result exists yet.** Six core Normal events plus three separately labelled mode-unknown context events; pooled core and selected-context diagnostics kept separate. Quickplay board identity left for Step2B.

One row/source event retained through technical validation; no ID/timestamp deduplication. Repeated keys/conflicting slots/unexpected types/NULL/blank names/fractional/nonfinite/unsafe floating integers diagnosed; no numeric COALESCE. Exact INT64 retained; finite integral FLOAT/DOUBLE in safe-integer range normalize after uniqueness checks. Negative/0/31 retained as technically valid, not semantically certified. Names unchanged; trim/case differences diagnostic only. Both dependency directions checked per event/pool/all-period/reported month, with affected-event OR counts and previous-observed-month set diagnostics. Aggregate-only11-column long output; no user IDs or event rows exported.

28 synthetic tests +11 parameter subtests and22 existing offline safety tests PASS. Local models do not execute SQL on synthetic/source rows. Existing evidence gives511,802 selected events and individual key counts; joint coverage/mapping still unknown. SQL13 raw-slot/key reconciliation and SQL14 level numeric reconciliation planned, with exact integer conservation. value joint coverage not included in this level/name-only scope.

**Dry Run succeeded:948,401,168 estimated bytes /0.883267417550087GiB <1GiB. Real SELECT=0; actual execution processing=0 bytes; dry-run actual byte fields NULL.** Existing infrastructure unchanged. No result CSV, new finding, Step2B, PowerBI files, git add/commit/push. Await explicit authorization for actual execution; git commits are now performed by the user.


## Step2A completed — Conditional level identity evidence (2026-12-08)

[CSV27 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) has17,109 aggregate rows;511,802 source events reconcile exactly to CSV05/13, and raw parameter/numeric counters reconcile to CSV13/14. [Results note](phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation), [offline validator](../scripts/validate_phase2_level_identity.py), [complete typed registry — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence).

Individual level key/non-null/valid510,530; individual name key/non-null/nonblank/valid462,309; joint key/non-null/valid462,309. Those equalities hold in this observed snapshot and do not collapse the definitions. Presence both462,309,level-only48,221,name-only0,neither1,272. No duplicates/conflicting slots/unexpected types/blank names/fractional/nonfinite or negative levels observed. Level0 and31 remain; meanings unresolved.

Core Normal joint-valid209,626/232,218 (90.271211%); selected-context462,309/511,802 (90.329659%). Both pools have32 levels/names/pairs, zero ambiguity in both directions and raw=normalized. Each event and monthly scope also has one-to-one observed mapping. **All joint-valid levels are DOUBLE**; all48,216 INT64 levels lack names, plus five unnamed DOUBLE completion levels. Missing-name selection is associated with storage, not proven random or caused by storage. INT64 has no empirical joint-valid FD; do not treat it as observed0% ambiguity or fill names as verified identity. Context pool includes mode-unknown generic events and is not pure Normal.

Temporal rows:6,020;1,232 first observations;4,788 comparisons;0 observed counterpart-set changes. Eight gap flags represent level_fail11/22 August versus previous observed June (both directions/representations); July is unobserved for those joint-valid mappings. No proof of global stability or absence of renaming follows. Monthly consistency does not verify sequence/order, start/outcome matching or attempts.

Preliminary decision: numeric level can be a candidate content attribute for later event-level linkage, with explicit mode/time/repeat/boundary rules and missing-name sensitivity; **level is not attempt ID or globally verified level ID**. Requiring a name excludes8,750 Normal starts. User-level candidate paths stay Requires Validation; attempt conversion stays Blocked. Step2B and attempt reconstruction not started.

Serialization repair preserves all191,879 registry records with typed composite-key round trips;191,866 PASS,0 FAIL,9 NOT VERIFIED,4 NOT APPLICABLE. Twelve regression +28 synthetic +22 safety tests PASS;11 subtests PASS. Historical SELECT processed948,401,168/billed948,961,280 bytes. Offline recovery SELECT0/DryRun0/additional bytes0; unchanged SQL/CSV checksum. F56/F57 document confirmed conditional evidence; F01–F55 preserved; no git write operations. Await review.


## Step2B preparation — Board & Screen Identifier Diagnostics (2026-12-08)

[SQL28](../sql/phase2/28_board_screen_identity.sql),[preparation contract](phase2_board_screen_identity_preparation.md),[synthetic tests](../tests/test_phase2_board_screen_identity.py). historical checkpoint. Board6 Quickplay events1,353,499 source rows;screen population34 inventory-supported labels5,697,343 rows,separate Normal6/Quickplay6/mode_unknown22 families. No all-family identity pool;generic screen events not assigned gameplay modes from names/classes/proximity.

Correlated extraction preserves event mass;one-key/slot/string/numeric validation before raw/normalized identity maps;exact board/class strings;safe integral screen IDs,with exact INT64 preserved. Global events include missing-ID rows;user-scoped metrics exclude invalid IDs explicitly. Internal user-value/determinant/month states are private;public output13 columns has aggregate board/ID values,user counts and histograms only,no raw/hashed user histories. Board/screen uniqueness,reuse,FD andsemantic identity distinguished. Both relationship directions,global vsuser scope andexact monthly additions/removals planned;no attempt/session/order/conversion inference.

25 synthetic +22 mock safety tests PASS;9 subtests PASS. Actual coverage/cardinality/reuse/mappings unmeasured. **One Dry Run succeeded as SQL validation but exceeded cap:1,142,201,168 bytes=1.0637577325105667GiB versus1,073,741,824.** Guard stopped;no SELECT,result CSV or additional Dry Run. Preparation note proposes column/functional subdivision with explicit snapshot/quality gates;exact user-scoped joint metrics may require separately authorized private staging if read-only redesign cannot fit. Monthly distinct/user histograms cannot simply be summed without loss of scope. Current SQL must not execute at1GiB.

F01–F57 andprevious SQL/CSV/infrastructure/Phase1 unchanged. No Step2C,PowerBI,git add/commit/push. Stop awaiting review/redesign authorization;no empirical findings.


## Step2B cost optimization and exact module redesign (2026-12-08)

[Measured preparation/redesign](phase2_board_screen_identity_preparation.md#cost-optimization--redesign--measured-review) retains source projection probes,unified candidate,A–D costs,all13 row-type/JSON-field ownership,coverage matrix,reconciliation andlimitations. OriginalSQL28 unchanged. Unified explicit target-leaf extraction retains all43 downstream CTE definitions and the original contract;Dry Run still1,142,201,168 bytes. Measured source-field increments sum exactly to that estimate;key534,570,756 anduser193,800,000 are major components. Repeated CTEs may affect runtime but no extra estimated scan multiplier was established.

SQL28A (quality/global mappings without users)948,401,168 bytes passes1GiB;B board/user,C screen/user,D joint/user each1,142,201,168 remain over cap. Complete hypothetical sum4,375,004,672 bytes=4.074540615GiB,not a saving andnot processed volume. A's missing user fields are explicitly deferred toD,not0/NULL. B/C partition entity kinds;five shared A/D row types require strict complete-key JSON deep merge. D retains exact user-scoped FD/monthly sets,no approximation or public user histories. Missing blocked modules cannot be inferred from global/marginal aggregates.

17 redesign +25 identity synthetic +22 safety tests PASS;11 subtests PASS.13 Dry Runs only (unified1,projection probes8,modules4),US/cache disabled/cap1GiB. No real SELECT,result CSV,private staging,Step2C,PowerBI,git add/commit/push. Full source snapshot consistency andall module cost gates must be resolved before execution. Private staging remains unauthorized;no scope/normalization reduction orcap increase. Stop awaiting review.

## Step2B — SQL28A observational gates: validated results (2026-12-08)

[Full tables/registry](phase2_board_screen_identity_preparation.md#sql28a--observational-execution-and-full-offline-validation-2026-12-08),[execution receipt — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). Exactly one A SELECT; processed948,401,168,billed948,961,280 bytes,US,cache disabled,cap1GiB. CSV57,272,473 aggregate rows; source events5,697,343. Technical checks17,617 PASS/0 FAIL. Empirical gate FAILs are preserved separately; no user-dependent field is zero-filled.

Storage-only omitted-slot invariants support conditional STRING-only B/numeric-only C at A's read. No common snapshot/source transfer is proved. Screen ID/class joint-key5,569,876 differs from joint-valid5,187,551:382,325 of383,147 DOUBLE records fail the conservative safe integer bound;822 DOUBLE and all5,186,729 signed INT64 records remain eligible. Normal joint-valid/source30.296962%,Quickplay93.751972%,mode-unknown93.594700%; representativeness of the selected subset is unknown. Negative IDs remain valid; source IDs beyond the normalization bound are not automatically called corrupt.

ID→class is observed functional on every joint-valid event/family context in raw/normalized mappings. Raw typed variants collapse benignly (Normal17,086→17,076 IDs;mode-unknown1,686,815→1,686,754),without changed class/mass. Reverse class→ID is not unique. On Quickplay joint-valid records, three raw board labels S,M,L have529 ambiguous ID determinants affecting13,307 events; event/month conflicts remain. Missing-ID84,567 board-valid records are outside this mapping evidence; their board distribution is NOT VERIFIED. No user scope is observed.

Keep strict G06/G07 equality FAILs. Separately, joint-only relations need ID-valid=joint-valid; counterpart-only events are outside the original relation and do not alone invalidate an ID-side lookup. G06-rel/G07-rel pass on observed nonempty contexts,but G08 ID→board fails. Thus evaluated family/event/month full-D lookups are rejected even after the eligibility clarification. A class-only component remains conditional/partial; it cannot complete D or the13-row-type contract.

Temporal ID→class has0 changed sets among20/192/521 Normal/Quickplay/unknown comparisons; ID→board3/192. Changes are observed set differences versus previous observed month,not renaming,ordered sequences or attempts. Gap flags never fill missing months.

F58/F59 in cumulative report record confirmed technical selection and conditional global mapping. Full exact pipeline remains BLOCKED / NOT VERIFIED. Required next review: exact board/user association architecture under cap and common-source/version enforcement; private staging remains separately authorized design,not an executed fallback. No B/C/D,attempt reconstruction,Step2C or funnel conversion. Stop awaiting review.


## Accelerated recorded-open activation contract — 2026-12-14

Owner accepts accelerated scope transition COMPLETE. [SQL29 preparation and execution proposal](phase2_recorded_open_activation.md) now defines the narrow first_open→later level_start/level_start_quickplay recorded-ID path. Earliest entry is selected before boundary filtering; 24-hour and 7-day horizon-specific mature populations use strict entry<t<deadline and deadline<=UTC upper bound. Ties are reported separately; invalid-open users excluded conservatively. Five focused generated-data SQL tests PASS. Existing findings/attempt blocks remain unchanged; no analytical results are claimed. Matching SQL29 Dry Run succeeded at 332,489,198 bytes (0.309654696 GiB), within 1 GiB; US/cache disabled, receipt linked from preparation. Separate execution approval is required.


## SQL29 executed checkpoint — 2026-12-14

One explicitly authorized execution after fresh mandatory Dry Run completed; [results/validation](phase2_recorded_open_activation.md). Technical recorded activation VERIFIED: 3435/4159 (24h) and3296/3921 (7d); first_open population4319 reconciled. Five synthetic tests and29 aggregate checks PASS. Source/measurement caveats remain; no common-population gain, acquisition, abandonment or attempt conversion is established. This dated checkpoint supersedes SQL29's preparation-only status above, not other candidates' blocks. No additional query authorized; next proposal is a common-mature comparison with earlier-G strata.


## SQL30 common-population preparation — 2026-12-14

Owner accepts SQL29 COMPLETE. [SQL30 contract, tests and proposed command](phase2_common_population_activation.md) reuses SQL29 anchor/source/earlier-G logic with a common7d-mature population, expected3921 IDs split1870/2051 (requires empirical reconciliation). Nested24h/7d starts and incremental[24h,168h) activation use fixed denominators. Exact continuous median/P75/P90/P95 are conditional on activation per horizon/stratum; not pooled from stratum quantiles. Five focused tests PASS; mandatory Dry Run332,489,198 bytes within1GiB, US/cache disabled. No analytical execution/results. No causal/new-user/abandonment interpretation; separate execution approval required.


## SQL30 executed checkpoint — 2026-12-16

[SQL30 results](phase2_common_population_activation.md) supersede preparation-only status. One approved SELECT after fresh mandatory Dry Run; unchanged SQL, cap1GiB.31 offline checks PASS; existing five preparation tests reused. Common3921/earlier-G1870/no-earlier-G2051 reconcile SQL29.24h/7d activated3229/3296; incremental67, gain1.708748pp, relative2.074946%, conditional late67/692=9.682081%. Zero nesting violations; exact conditional quantiles ordered and inside deadlines. Individual chronology/order statistics not independently re-observed from aggregate outputs. Observed gains/stratum gaps are not causal; no-earlier-G is not confirmed new. Ready to close recorded-open scope pending review and separately prepare Normal same-level recorded sequence. No additional query authorization.


## SQL29–30 closure and SQL31 preparation — 2026-12-16

Owner accepts SQL29–30 COMPLETE and closes recorded-open activation within its recorded-data scope; F60–F65/measurement caveats retained. [SQL31 contract](phase2_normal_same_level_sequences.md) prepares Normal first-start→strictly later same-normalized-level marker paths at30min/2h/24h with maturity, invalid/missing level and ambiguous-first-entry exclusions, repeat/tie/co-emission/unmatched-outcome diagnostics. Eight focused synthetic cases PASS. No attempt reconstruction: end!=assumed success; retry/reset are not automatic attempt boundaries. Mandatory Dry Run1,130,801,168 bytes exceeds1GiB by57,059,344: execution BLOCKED, no analytical results/new findings. Reuse SQL27 normalization and SQL28A limitations; no reconstruction. Source-scope or projection redesign requires review and fresh matching Dry Run before any execution approval.


## SQL31 one-cycle optimization result — 2026-12-16

Preparation/synthetic validation accepted; one bounded revision completed. [Evidence and trade-offs](phase2_normal_same_level_sequences.md) preserve original SQL/hash/estimate. Explicit typed-slot projection/presence-only STRING and first-start window annotations remove unused intermediate contents/a rejoin; original numeric normalization, admitted-entry onward logic, full period, events, windows/maturity and ambiguity diagnostics unchanged. Thirteen differential/nested-source synthetic cases PASS. One revised Dry Run remains1,130,801,168 bytes,0% reduction,57,059,344 over1GiB. Minimum observed estimate-admission cap1,130,801,168 is informational; cap unchanged. COST-BLOCKED; no empirical result or second cycle. Stop for review of deferred or explicitly changed future scope.
