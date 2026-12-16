# Phase 2 Metric Definitions

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Current status 2026-12-08: **Phase2.6 Completed for local technical validation/documentation; interpretation Requires Validation**. The [final validation contract](phase2_cohort_retention_validation.md) controls current acceptance. Dated implementation sections below retain their original checkpoint scope.

Phase2.7 current status: **Steps1 and2A Completed;Step2B SQL28A observational execution/validation Completed;full exact pipeline BLOCKED / NOT VERIFIED.** [Funnel methodology](phase2_funnel_methodology.md) and [conditional level identity results](phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation) define the current evidence and remaining gates. No ordered funnel or attempt conversion has been computed; Gameplay Funnel Conversion remains Blocked.

Prepared 2026-12-06 from retained aggregate results 01–14 and `phase2_progress.md` only. No new queries or metric calculations were performed for this documentation. Source: `firebase-public-project.analytics_153293282.events_*`, 2018-06-12–2018-10-03.

This is an obfuscated demonstration sample. Every daily table contains exactly 50,000 rows; the selection mechanism is unknown. Completeness, randomness and representativeness are not established. Results describe recorded rows and pseudonymous identifiers, not the full application or known people. The source limitation was verified in the prior audit against [Google's dataset documentation](https://developers.google.com/analytics/bigquery/app-gaming-demo-dataset); this phase made no external requests.

Updated 2026-12-07 at Phase 2.4 close: New Observed Users now explicitly follows the any-event O contract implemented in SQL 15. New Engaged Users and New Gameplay Users are separate potential metrics, not calculated here.

Updated 2026-12-07 after Phase 2.5 Step 4: session sections now reflect implemented SQL 18–20. The all-session inclusion policy explicitly supersedes the earlier boundary-exclusion proposal. Session metrics remain **Requires Validation**. Non-session preparation-stage statements below retain their original scope.

Updated 2026-12-07 after Phase 2.5 Step 5: Recorded Engagement Time is implemented in SQL 21 under an explicit user_engagement / nonnegative INT64 baseline; **Requires Validation** is retained. The implemented daily contract below supersedes the earlier numeric-slot proposal for this baseline.

Updated 2026-12-07 at Phase 2.5 close: **Phase 2.5 Completed** for implementation/local validation/documentation. Reconstructed session metrics and Recorded Engagement Time retain **Requires Validation**. [Final validation and Power BI contract](phase2_engagement_sessionization_validation.md) governs the cross-query checks and Power BI import/DAX/arbitrary-date-range contract; completion does not validate measurement semantics or source representativeness.

## Scope, statuses and shared rules

The original preparation-stage contracts were preliminary, not targets or deployment recommendations. Implemented session contracts and daily evidence are now documented below for SQL 18–20; their semantic status is unchanged. Ready = implementable as explicitly labelled observed-sample description, not verified population truth. Requires Validation = a necessary semantic/methodological choice remains open. Blocked = essential evidence is missing for the intended interpretation.

Identity: user_pseudo_id is an opaque pseudonymous identifier, not a person. Exclude NULL/blank IDs from identity metrics, retaining exclusion diagnostics; do not join to user_id or merge devices. Preserve source rows, including 207 candidate duplicate groups, until a defensible rule is approved. No metric denominator may be counted on a flattened parameter table. Missing parameter, zero, NULL, invalid value and absent schema field stay distinct.

**Calendar proposal:** reported event_date is the baseline observed calendar label, because it agrees with table suffix throughout this sample. Its timezone is unknown; do not call it UTC. Keep safe positive event_timestamp in UTC for ordering and UTC sensitivity. Do not infer the property's timezone from a one-day date offset. Anchor and return dates must use the same validated calendar; first-touch-to-reported-date conversion is not yet resolved. Until that is resolved, retention calendar/anchor variants remain Requires Validation. A UTC sensitivity must use consistently converted dates and explicit boundary coverage; do not blindly reuse reported-date boundaries.

**Coverage:** rolling WAU = trailing 7 calendar days inclusive; rolling MAU = trailing 30, not calendar month. Leading incomplete windows are unavailable. A covered day with no qualifying observations can yield observed zero; a missing/uncovered day is NULL. Source-table coverage does not establish full app-event coverage. Every published rate must display numerator, denominator, date scope, event allowlist and status. Ratio-of-sums and mean-of-daily-ratios are different estimands and must be named separately.

**Activity sets:** O = any event; E/G are exactly the baseline candidates in the [taxonomy](phase2_event_taxonomy.md#candidate-active-user-definitions). Do not silently include screen/background/technical events in E. The strict Engagement allowlist does not cover all potential interactions with the application; absence of an E event does not establish absence of interaction. Until allowlists are validated, E/G-derived metrics inherit Requires Validation. No product targets or causal interpretation are supported.

## Metric status index

| Metric | Status |
|---|---|
| Observed DAU | Ready |
| Observed WAU | Ready |
| Observed MAU | Ready |
| Engagement DAU | Requires Validation |
| Gameplay DAU | Requires Validation |
| DAU/WAU Stickiness | Ready |
| DAU/MAU Stickiness | Ready |
| New Observed Users | Requires Validation |
| Events per Active User | Ready |
| Recorded Session Starts | Ready |
| Reconstructed Sessions | Requires Validation |
| Sessions per Active User | Requires Validation |
| Observed Session Duration | Requires Validation |
| Recorded Engagement Time | Requires Validation |
| D1 Retention | Requires Validation |
| D7 Retention | Requires Validation |
| D30 Retention | Requires Validation |
| Level Starts | Ready |
| Level Completions | Ready |
| Gameplay Funnel Conversion | Blocked |
| Purchase Event Rate | Ready |
| ARPU | Blocked |
| ARPPU | Blocked |

## Observed DAU

**Status: Ready.**

- **Business question:** How many distinct identifiers have any recorded event in the trailing 1-day window?
- **Formula:** |O_[d-0,d]| (distinct-ID union, not the sum of daily counts)
- **Numerator:** Distinct eligible user_pseudo_id with any event on dates d-0 through d inclusive.
- **Denominator:** Not applicable: a distinct count, not a rate.
- **Grain:** One calendar endpoint d; rolling window.
- **Required fields/events:** user_pseudo_id, strictly parsed event_date; all 37 event types.
- **Inclusions and exclusions:** Use all recorded event types, including technical/background. Require 1 source-covered calendar days; suppress incomplete leading windows, do not call a shorter window WAU/MAU. No deduplication by the candidate tuple.
- **NULL/zero policy:** Exclude NULL/blank IDs; invalid dates are quarantined. No qualifying IDs on a source-covered day/window yields 0. Missing source coverage yields NULL, not 0.
- **Interpretation limits:** Observed identifiers only. Technical-only activity is included by definition. 50,000 rows/day and unknown selection invalidate full-population activity inference. MAU means rolling 30 days, not calendar month.
- **Readiness gate:** Ready only for this explicit recorded-activity contract using event_date; not Ready as full-app active users.

## Observed WAU

**Status: Ready.**

- **Business question:** How many distinct identifiers have any recorded event in the trailing 7-day window?
- **Formula:** |O_[d-6,d]| (distinct-ID union, not the sum of daily counts)
- **Numerator:** Distinct eligible user_pseudo_id with any event on dates d-6 through d inclusive.
- **Denominator:** Not applicable: a distinct count, not a rate.
- **Grain:** One calendar endpoint d; rolling window.
- **Required fields/events:** user_pseudo_id, strictly parsed event_date; all 37 event types.
- **Inclusions and exclusions:** Use all recorded event types, including technical/background. Require 7 source-covered calendar days; suppress incomplete leading windows, do not call a shorter window WAU/MAU. No deduplication by the candidate tuple.
- **NULL/zero policy:** Exclude NULL/blank IDs; invalid dates are quarantined. No qualifying IDs on a source-covered day/window yields 0. Missing source coverage yields NULL, not 0.
- **Interpretation limits:** Observed identifiers only. Technical-only activity is included by definition. 50,000 rows/day and unknown selection invalidate full-population activity inference. MAU means rolling 30 days, not calendar month.
- **Readiness gate:** Ready only for this explicit recorded-activity contract using event_date; not Ready as full-app active users.

## Observed MAU

**Status: Ready.**

- **Business question:** How many distinct identifiers have any recorded event in the trailing 30-day window?
- **Formula:** |O_[d-29,d]| (distinct-ID union, not the sum of daily counts)
- **Numerator:** Distinct eligible user_pseudo_id with any event on dates d-29 through d inclusive.
- **Denominator:** Not applicable: a distinct count, not a rate.
- **Grain:** One calendar endpoint d; rolling window.
- **Required fields/events:** user_pseudo_id, strictly parsed event_date; all 37 event types.
- **Inclusions and exclusions:** Use all recorded event types, including technical/background. Require 30 source-covered calendar days; suppress incomplete leading windows, do not call a shorter window WAU/MAU. No deduplication by the candidate tuple.
- **NULL/zero policy:** Exclude NULL/blank IDs; invalid dates are quarantined. No qualifying IDs on a source-covered day/window yields 0. Missing source coverage yields NULL, not 0.
- **Interpretation limits:** Observed identifiers only. Technical-only activity is included by definition. 50,000 rows/day and unknown selection invalidate full-population activity inference. MAU means rolling 30 days, not calendar month.
- **Readiness gate:** Ready only for this explicit recorded-activity contract using event_date; not Ready as full-app active users.

## Engagement DAU

**Status: Requires Validation.**

- **Business question:** How many observed identifiers have a qualifying engagement action?
- **Formula:** |E_d|
- **Numerator:** Distinct eligible IDs with at least one E event on d.
- **Denominator:** Not applicable: distinct count.
- **Grain:** Identifier-day rolled to day.
- **Required fields/events:** user_pseudo_id, event_date, event_name; E allowlist in taxonomy.
- **Inclusions and exclusions:** Baseline E=G plus select_content/challenge_a_friend/challenge_accepted. Exclude technical, background-only, acquisition/session-start-only and monetization-only days. screen_view and positive user_engagement are separate sensitivity variants, not baseline.
- **NULL/zero policy:** Exclude NULL/blank IDs and invalid dates. Zero only on covered days with no qualifying IDs; missing source day NULL.
- **Interpretation limits:** Event names do not prove foreground action; allowlist and obfuscation limit interpretation.
- **Readiness gate:** Validate event-action contract and approve E; retain sensitivity definitions/version.

## Gameplay DAU

**Status: Requires Validation.**

- **Business question:** How many observed identifiers show gameplay-context activity?
- **Formula:** |G_d|
- **Numerator:** Distinct eligible IDs with at least one G event on d.
- **Denominator:** Not applicable: distinct count.
- **Grain:** Identifier-day rolled to day.
- **Required fields/events:** user_pseudo_id, event_date, event_name; G in taxonomy.
- **Inclusions and exclusions:** Use explicit G including both modes and progression evidence. Exclude no_more_extra_steps until action semantics are checked; never require every gameplay event to have a level key.
- **NULL/zero policy:** Exclude invalid IDs/dates; covered-day empty set gives 0, missing source gives NULL.
- **Interpretation limits:** Outcome events can imply context but not a completed unique attempt. Unknown source selection may miss active identifiers.
- **Readiness gate:** Approve gameplay allowlist and distinguish standard/Quickplay dimensions.

## DAU/WAU Stickiness

**Status: Ready.**

- **Business question:** How much of the trailing observed audience is recorded on the endpoint day?
- **Formula:** Observed_DAU(d) / Observed_WAU(d)
- **Numerator:** Distinct O IDs on endpoint d.
- **Denominator:** Distinct O IDs across trailing 7 complete calendar days ending d.
- **Grain:** Day; endpoint ratio, not a mean-daily or calendar-month variant.
- **Required fields/events:** Same fields and O event set as Observed DAU/WAU.
- **Inclusions and exclusions:** Numerator must be a subset of denominator under identical identity/date/eligibility filters. Suppress incomplete rolling windows. E/G variants require their own definitions and validation.
- **NULL/zero policy:** Zero denominator => NULL with denominator=0; invalid/missing days => NULL. Do not output 0% for unavailable windows.
- **Interpretation limits:** Not visit frequency or probability for the app population; technical activity and fixed-row selection affect both sets.
- **Readiness gate:** Ready for Observed O variant only; any E/G variant inherits Requires Validation.

## DAU/MAU Stickiness

**Status: Ready.**

- **Business question:** How much of the trailing observed audience is recorded on the endpoint day?
- **Formula:** Observed_DAU(d) / Observed_MAU(d)
- **Numerator:** Distinct O IDs on endpoint d.
- **Denominator:** Distinct O IDs across trailing 30 complete calendar days ending d.
- **Grain:** Day; endpoint ratio, not a mean-daily or calendar-month variant.
- **Required fields/events:** Same fields and O event set as Observed DAU/MAU.
- **Inclusions and exclusions:** Numerator must be a subset of denominator under identical identity/date/eligibility filters. Suppress incomplete rolling windows. E/G variants require their own definitions and validation.
- **NULL/zero policy:** Zero denominator => NULL with denominator=0; invalid/missing days => NULL. Do not output 0% for unavailable windows.
- **Interpretation limits:** Not visit frequency or probability for the app population; technical activity and fixed-row selection affect both sets.
- **Readiness gate:** Ready for Observed O variant only; any E/G variant inherits Requires Validation.

## New Observed Users

**Status: Requires Validation.**

- **Business question:** Which identifiers are first observed through any recorded event in the available sample?
- **Formula:** Count eligible IDs u where min O-event activity_date over the entire available sample = d.
- **Numerator:** Distinct eligible IDs first observed in O on d, including technical/background event types.
- **Denominator:** Not applicable: count.
- **Grain:** Identifier first-seen date; aggregate by day.
- **Required fields/events:** user_pseudo_id, event_date; any recorded event, with no E/G allowlist requirement.
- **Inclusions and exclusions:** Exclude NULL/blank IDs and invalid dates. No first_open or first-touch requirement. Search earliest appearance over the entire available sample, not only a reporting slice. Label observation-start observations as left-truncated. This matches new_observed_users in SQL/CSV 15 for 2018-06-12–2018-10-03.
- **NULL/zero policy:** Invalid ID/date excluded and counted diagnostically. No eligible recorded event => no observed anchor, not a new user at zero time. Covered empty day => 0.
- **Interpretation limits:** First observed is not a new installation, acquisition or a new person; source selection hides prior activity. Extending the available sample backwards can change the first-observed date.
- **Readiness gate:** Retain source-coverage, identity and reported-calendar validation before reuse. E/G semantic approval is not a prerequisite for this O-based definition. The existing Requires Validation status is retained; this documentation correction does not establish installation semantics.

### Separate potential first-activity metrics

These are separately named candidates, not calculated or implemented here; both inherit **Requires Validation** from their respective activity definitions.

| Potential metric | First-observation contract |
|---|---|
| New Engaged Users | Eligible IDs whose first Engagement (E) event in the entire available sample occurs on d. |
| New Gameplay Users | Eligible IDs whose first Gameplay (G) event in the entire available sample occurs on d. |

Use the same valid-ID and reported-date rules as above, with the corresponding explicit allowlist. An ID with no qualifying E/G event has no corresponding anchor. First O, first E and first G dates can differ; none of these three metrics is equivalent to new installations. The separate proposed E-based retention anchor remains a retention candidate and does not redefine New Observed Users.

## Events per Active User

**Status: Ready.**

- **Business question:** How many recorded events correspond to each observed active identifier in a fixed window?
- **Formula:** Recorded eligible O-event rows in W / |O_W|.
- **Numerator:** All O-event rows with valid ID/date in W, retaining candidate duplicates.
- **Denominator:** Distinct IDs in those same eligible O-event rows in W.
- **Grain:** Reporting window W; event count divided by union of IDs.
- **Required fields/events:** event_name, event_date, user_pseudo_id; O event set.
- **Inclusions and exclusions:** Use same population/window for both terms. E/G versions must use the matching event set and denominator and be labelled separately.
- **NULL/zero policy:** Drop invalid IDs/dates from both terms; do not retain anonymous numerator-only rows. Zero denominator => NULL.
- **Interpretation limits:** Not events per real person or a frequency estimate under random sampling. Fixed 50,000 daily rows constrains the numerator.
- **Readiness gate:** Ready for observed O contract; E/G variants inherit allowlist validation.

## Recorded Session Starts

**Status: Ready.**

- **Business question:** How many session_start rows are present?
- **Formula:** Count eligible event rows where event_name=session_start in W.
- **Numerator:** Recorded session_start rows.
- **Denominator:** Not applicable: count.
- **Grain:** Event row; aggregate by day/window.
- **Required fields/events:** event_name, event_date; user_pseudo_id for identified variant.
- **Inclusions and exclusions:** Baseline is a record count. Preserve rows, do not force one start per candidate tuple or use screen IDs. Identified count excludes invalid IDs and is labelled separately.
- **NULL/zero policy:** Invalid date excluded/flagged; covered-day no starts => 0. Missing source day => NULL.
- **Interpretation limits:** Not a verified count of unique sessions. No session key; 74,353 starts in audit are emissions, not a measured session population.
- **Readiness gate:** Ready as recorded-row count only.

## Reconstructed Sessions

**Status: Requires Validation.**

- **Business question:** How many inactivity-separated activity sequences can be reconstructed?
- **Formula:** For each ID, 1 + count successive eligible-event gaps > 30 minutes; sum sequences in reporting scope.
- **Numerator:** Reconstructed sequence starts under fixed inactivity threshold.
- **Denominator:** Not applicable: session count.
- **Grain:** ID × reconstructed sequence; rolled up by session start day.
- **Required fields/events:** user_pseudo_id, valid event_timestamp, event_name; reported event_date for attribution. Separate O/E/G baseline-v1 streams, as implemented in SQL 18–20.
- **Inclusions and exclusions:** Sort across midnight by absolute UTC time, do not reset at date boundaries; tie timestamps are peers and do not create new sessions. A gap exactly 30 min remains in-session. Never insert excluded technical-only events into E/G to bridge gaps; O intentionally retains all events. Compare 15/30/60 minute thresholds on identical IDs/input/window. session_start is diagnostic, not a forced boundary.
- **NULL/zero policy:** Invalid ID/time excluded and counted; missing parameters do not erase otherwise valid activity. No eligible events => 0 sessions in covered scope. No coverage => NULL.
- **Interpretation limits:** Missing events can split/erase sessions; start/end observation boundaries truncate sequences. Not equivalence to GA sessions or true visits.
- **Readiness gate:** Approve E, tie/boundary policy and threshold sensitivity; report sample coverage and left/right boundary flags.

## Sessions per Active User

**Status: Requires Validation.**

- **Business question:** How many reconstructed activity sequences correspond to an active identifier?
- **Formula:** Reconstructed session starts assigned to W / distinct session-active IDs in W.
- **Numerator:** Sessions whose first observed eligible event is in W.
- **Denominator:** Distinct IDs in sessions assigned to W (the same start-assigned population).
- **Grain:** Window W; sessions divided by distinct session-active IDs.
- **Required fields/events:** Validated reconstructed sessions, sequence start date and ID.
- **Inclusions and exclusions:** Use start-assigned sessions and same ID population; display carry-in sessions separately, not silently counted as new starts. A Recorded Starts per Observed User diagnostic is a different metric.
- **NULL/zero policy:** Missing reconstruction => NULL; zero eligible denominator => NULL; never use zero to hide missing session definition.
- **Interpretation limits:** Inherits session truncation and unknown sampling. This denominator is explicitly session-start-active, not silently Engagement DAU.
- **Readiness gate:** Reconstruction must be validated before this rate; report numerator/denominator and assignment rule.

## Observed Session Duration

**Status: Requires Validation.**

- **Business question:** What elapsed span is visible within a reconstructed sequence?
- **Formula:** For each sequence s: max valid event_ts - min valid event_ts; report median and labelled quantiles.
- **Numerator:** Per-sequence elapsed observed seconds; for mean only, sum spans.
- **Denominator:** For mean only, eligible sequences; per-sequence span has no denominator.
- **Grain:** Reconstructed sequence; distribution by start date/mode.
- **Required fields/events:** Validated sequences and valid UTC event timestamps.
- **Inclusions and exclusions:** One-event session span=0 with singleton flag. Implemented SQL 18–20 summaries include all singleton and potentially boundary-censored sequences, with separate diagnostics. This explicitly supersedes the earlier primary-distribution exclusion proposal. No inferred tail to timeout and no post_score.time substitution.
- **NULL/zero policy:** Missing or invalid bounds => NULL; singleton valid bounds => 0. Empty eligible set => NULL summary, with n=0.
- **Interpretation limits:** Observed span is not foreground play time and can include idle gaps; incompletely observed sequence can underestimate a real visit.
- **Readiness gate:** Validate sessions and censoring policy; inspect observed-span sensitivity at 15/30/60 minutes.

## Recorded Engagement Time

**Status: Requires Validation.**

- **Business question:** How much engagement time is recorded in eligible parameter emissions?
- **Formula:** Sum one eligible nonnegative INT64 engagement_time_msec per retained user_engagement event, first by ID×reported date and then by date; divide by 1000 under the millisecond conversion convention. Duplicate candidate events are retained.
- **Numerator:** Recorded eligible parameter values; preserve event-level missing/conflict counts.
- **Denominator:** No denominator for total; any per-user derivative requires a separately specified matching active set.
- **Grain:** Event value then ID-day/day/window aggregation.
- **Required fields/events:** event_name=user_engagement, event_params.engagement_time_msec, user_pseudo_id, event_date.
- **Inclusions and exclusions:** SQL21 baseline accepts exactly one matching key with a non-NULL nonnegative INT64 slot; genuine zero, large values and duplicate candidate events are retained. Repeated keys and unsuitable INT64 values are invalid. Prior CSV13/14 establishes INT64-only storage with no multi-slot conflicts; SQL21 reads key/int_value and does not repeat the other-slot audit. No other event_name or numeric storage type is automatically added.
- **NULL/zero policy:** Absent key is NULL, not zero (7 audited events lack it); report known subtotal and coverage, not an unconditional complete total. All missing => NULL, not 0.
- **Interpretation limits:** Units, accumulation, overlap and background semantics not verified. Maximum 5,243,585 and 7 zeros are observed diagnostics, not corrected durations.
- **Readiness gate:** Verify unit and accumulation contract; do not equate this with observed session span or real foreground time.

## D1 Retention

**Status: Requires Validation.**

- **Business question:** Which eligible cohort identifiers have recorded qualifying return activity on exactly day 1?
- **Formula:** |{u in C_c: qualifying activity on c+1}| / |C_c|, only fully observable eligible cohort dates.
- **Numerator:** Distinct cohort IDs with E return activity on exact calendar day c+1.
- **Denominator:** Distinct IDs assigned once to anchor date c, with source follow-up through c+1.
- **Grain:** Cohort date c × anchor method × day horizon; optional explicitly defined segments.
- **Required fields/events:** user_pseudo_id, event_date/event_timestamp, first_open, user_first_touch_timestamp; E return allowlist.
- **Inclusions and exclusions:** Three anchor alternatives below; freeze common timezone and return set. Include C_c only if c>=observation start and c+1<=last complete date. Late cohorts are censored/unavailable, never non-returners. All three horizons use one eligible cohort-date set when directly comparing D1/D7/D30.
- **NULL/zero policy:** Invalid/missing anchor => separate excluded/unknown category, never substitute silently. Zero cohort denominator => NULL. No observed return in fully observable eligible cohort => 0 observed return, not proof of no true activity.
- **Interpretation limits:** Selection and absent events bias observed retention. first_open/first-touch conflicts and left truncation prevent interpreting it as install retention. Day-N is not rolling retention or an N-day cumulative return.
- **Readiness gate:** Approve anchor/calendar/return-set contract, maturity and common-ID sensitivity before implementation. No retention result computed.

## D7 Retention

**Status: Requires Validation.**

- **Business question:** Which eligible cohort identifiers have recorded qualifying return activity on exactly day 7?
- **Formula:** |{u in C_c: qualifying activity on c+7}| / |C_c|, only fully observable eligible cohort dates.
- **Numerator:** Distinct cohort IDs with E return activity on exact calendar day c+7.
- **Denominator:** Distinct IDs assigned once to anchor date c, with source follow-up through c+7.
- **Grain:** Cohort date c × anchor method × day horizon; optional explicitly defined segments.
- **Required fields/events:** user_pseudo_id, event_date/event_timestamp, first_open, user_first_touch_timestamp; E return allowlist.
- **Inclusions and exclusions:** Three anchor alternatives below; freeze common timezone and return set. Include C_c only if c>=observation start and c+7<=last complete date. Late cohorts are censored/unavailable, never non-returners. All three horizons use one eligible cohort-date set when directly comparing D1/D7/D30.
- **NULL/zero policy:** Invalid/missing anchor => separate excluded/unknown category, never substitute silently. Zero cohort denominator => NULL. No observed return in fully observable eligible cohort => 0 observed return, not proof of no true activity.
- **Interpretation limits:** Selection and absent events bias observed retention. first_open/first-touch conflicts and left truncation prevent interpreting it as install retention. Day-N is not rolling retention or an N-day cumulative return.
- **Readiness gate:** Approve anchor/calendar/return-set contract, maturity and common-ID sensitivity before implementation. No retention result computed.

## D30 Retention

**Status: Requires Validation.**

- **Business question:** Which eligible cohort identifiers have recorded qualifying return activity on exactly day 30?
- **Formula:** |{u in C_c: qualifying activity on c+30}| / |C_c|, only fully observable eligible cohort dates.
- **Numerator:** Distinct cohort IDs with E return activity on exact calendar day c+30.
- **Denominator:** Distinct IDs assigned once to anchor date c, with source follow-up through c+30.
- **Grain:** Cohort date c × anchor method × day horizon; optional explicitly defined segments.
- **Required fields/events:** user_pseudo_id, event_date/event_timestamp, first_open, user_first_touch_timestamp; E return allowlist.
- **Inclusions and exclusions:** Three anchor alternatives below; freeze common timezone and return set. Include C_c only if c>=observation start and c+30<=last complete date. Late cohorts are censored/unavailable, never non-returners. All three horizons use one eligible cohort-date set when directly comparing D1/D7/D30.
- **NULL/zero policy:** Invalid/missing anchor => separate excluded/unknown category, never substitute silently. Zero cohort denominator => NULL. No observed return in fully observable eligible cohort => 0 observed return, not proof of no true activity.
- **Interpretation limits:** Selection and absent events bias observed retention. first_open/first-touch conflicts and left truncation prevent interpreting it as install retention. Day-N is not rolling retention or an N-day cumulative return.
- **Readiness gate:** Approve anchor/calendar/return-set contract, maturity and common-ID sensitivity before implementation. No retention result computed.

## Level Starts

**Status: Ready.**

- **Business question:** How many named level-start records occur in each mode?
- **Formula:** Count rows with level_start or level_start_quickplay, separately by mode.
- **Numerator:** Eligible recorded start-event rows.
- **Denominator:** Not applicable: count.
- **Grain:** Event row; day × mode; level/board dimension only after normalization.
- **Required fields/events:** event_name, event_date; user_pseudo_id for identified subset; level/board optional.
- **Inclusions and exclusions:** Count start records even if optional level key is missing; keep standard/Quickplay separate. Do not count retry/reset as starts without a validated attempt contract.
- **NULL/zero policy:** Invalid date => excluded/flagged. Missing level/board => Unknown dimension, not event deletion. Covered empty group => 0.
- **Interpretation limits:** Ready for emission counts, not unique started attempts or successful acquisition of a level.
- **Readiness gate:** Ready for observed starts by mode; attempts and level matching require validation.

## Level Completions

**Status: Ready.**

- **Business question:** How many named completion records occur in each mode?
- **Formula:** Count level_complete or level_complete_quickplay rows separately by mode.
- **Numerator:** Recorded completion-event rows.
- **Denominator:** Not applicable: count.
- **Grain:** Event row; day × mode; optional validated level/board.
- **Required fields/events:** event_name, event_date; level, level_name, board, value as optional context.
- **Inclusions and exclusions:** Do not add level_up, completed_5_levels or level_end as equivalent completions. Preserve completion rows missing level/value.
- **NULL/zero policy:** Invalid date excluded/flagged; absent dimension Unknown; covered empty group => 0.
- **Interpretation limits:** Not distinct completed attempts; 1,272 level_complete rows lack level and value; milestone double counting would inflate results.
- **Readiness gate:** Ready for recorded-event counts; business outcome semantics and attempt uniqueness remain unverified.

## Gameplay Funnel Conversion

**Status: Blocked.**

- **Business question:** What fraction of eligible started attempts reaches a validated completion?
- **Formula:** Distinct valid started attempts with linked completion / distinct eligible started attempts.
- **Numerator:** Started attempts with one validated linked completion under explicit mode/level/order/timeout rules.
- **Denominator:** Distinct eligible attempts, with sufficient follow-up and unambiguous start.
- **Grain:** Attempt × mode/level; aggregate by attempt-start cohort.
- **Required fields/events:** Stable attempt/session link, event ordering, mode, level/board and start/completion events; no verified attempt ID currently.
- **Inclusions and exclusions:** Do not use the candidate tuple as unique ID. Require attempt linkage and follow-up; censor unresolved boundary attempts. Treat retries/resets, simultaneous events and multiple completions explicitly. Post-completion event counts do not identify attempts.
- **NULL/zero policy:** Unknown/ambiguous attempt mapping => separate unresolved group, not automatic fail or success. Zero valid denominator => NULL.
- **Interpretation limits:** Complete-event count / start-event count is at most an emission ratio, not a confirmed funnel conversion.
- **Readiness gate:** Blocked until a defensible attempt-linking contract and sensitivity/coverage assessment exist.

## Purchase Event Rate

**Status: Ready.**

- **Business question:** What share of observed active identifiers has at least one purchase emission in the same window?
- **Formula:** |{u in O_W: at least one in_app_purchase in W}| / |O_W|.
- **Numerator:** Distinct eligible IDs with at least one in_app_purchase row in W.
- **Denominator:** Distinct O active IDs in W, same identity/date filters.
- **Grain:** Reporting window; ID-level incidence.
- **Required fields/events:** event_name, user_pseudo_id, event_date; in_app_purchase and O activity.
- **Inclusions and exclusions:** Count IDs, not event_count. Do not imply validated purchase or equate 27 events to 27 confirmed payments. No filtering by validated until its values are understood.
- **NULL/zero policy:** Exclude invalid ID/date from both sets; zero denominator => NULL. No purchase event in covered eligible set => 0 recorded incidence.
- **Interpretation limits:** Purchase emission rate, not verified paying-user conversion. Currency/price need not be interpreted for this nonmonetary diagnostic; unknown source selection remains.
- **Readiness gate:** Ready only with the explicit Purchase Event Rate label; verified payer conversion Requires Validation.

## ARPU

**Status: Blocked.**

- **Business question:** How much verified comparable monetary revenue corresponds to an eligible active identifier?
- **Formula:** Verified normalized net-or-gross purchase revenue in W / eligible denominator (contract must choose gross or net).
- **Numerator:** Verified deduplicated monetary transactions in one comparable currency/unit; never sum virtual-currency spends, rewards or repeated user_ltv snapshots.
- **Denominator:** Distinct eligible O active identifiers in W.
- **Grain:** Window W and verified currency/revenue scope.
- **Required fields/events:** in_app_purchase currency/price/quantity/value, validation and transaction identity; possible event_value_in_usd only after reconciliation.
- **Inclusions and exclusions:** Verify scale, currency, price-vs-value, quantity multiplication, refunds/taxes, validation code and deduplication. No transaction_id observed; stable alternative not established. Do not assume integer micros or use user_ltv as event revenue.
- **NULL/zero policy:** Unknown amount/currency/validation => incomplete revenue, not zero. Missing/zero denominator => NULL; ARPPU with no verified payers is undefined. Zero revenue only if complete valid revenue scope proves it.
- **Interpretation limits:** Only 27 purchase emissions; selection, obfuscation and unknown units prevent monetary conclusions.
- **Readiness gate:** Blocked until monetary units, scope, transaction validity and aggregation/deduplication contract are checked. Do not calculate now.

## ARPPU

**Status: Blocked.**

- **Business question:** How much verified comparable monetary revenue corresponds to an eligible payer identifier?
- **Formula:** Verified normalized net-or-gross purchase revenue in W / eligible denominator (contract must choose gross or net).
- **Numerator:** Verified deduplicated monetary transactions in one comparable currency/unit; never sum virtual-currency spends, rewards or repeated user_ltv snapshots.
- **Denominator:** Distinct IDs with at least one verified monetary purchase in W, same revenue scope.
- **Grain:** Window W and verified currency/revenue scope.
- **Required fields/events:** in_app_purchase currency/price/quantity/value, validation and transaction identity; possible event_value_in_usd only after reconciliation.
- **Inclusions and exclusions:** Verify scale, currency, price-vs-value, quantity multiplication, refunds/taxes, validation code and deduplication. No transaction_id observed; stable alternative not established. Do not assume integer micros or use user_ltv as event revenue.
- **NULL/zero policy:** Unknown amount/currency/validation => incomplete revenue, not zero. Missing/zero denominator => NULL; ARPPU with no verified payers is undefined. Zero revenue only if complete valid revenue scope proves it.
- **Interpretation limits:** Only 27 purchase emissions; selection, obfuscation and unknown units prevent monetary conclusions.
- **Readiness gate:** Blocked until monetary units, scope, transaction validity and aggregation/deduplication contract are checked. Do not calculate now.

## Retention anchor alternatives and comparison design

All three methods assign at most one anchor per identifier. An anchor is a measurement convention, not a discovered true installation date.

| Anchor | Proposed assignment | Known evidence | Inclusion / unresolved cases |
|---|---|---|---|
| first_open | Earliest valid first_open timestamp, with that event's reported date for the reported-calendar variant | 4,319 IDs have first_open; 3 have several; 3,598 have activity before first observed first_open | Never treat repeated first_open as new people. Flag earlier activity; do not automatically discard it. Anchor absence is missing, not nonreturn. Earliest observed first_open may miss an earlier actual emission. |
| first-touch | Earliest distinct valid positive user_first_touch_timestamp, converted to a common agreed calendar | All 15,175 IDs have one distinct valid first-touch in observed records; UTC classification: 9,086 before window, 6,078 within, 11 after | Exclude outside-window anchors from incident-cohort estimation, report them separately. After-window classification is UTC-sensitive. First-touch-after-event and anchor disagreements require flags. Cannot assume UTC and event_date are interchangeable. |
| first observed active event | Earliest observed E event in the full retained window, then use its agreed calendar date | Not yet calculated; earliest active date is not available in retained per-ID exports | Left-truncated at observation start; new observed is not newly acquired. Do not silently switch to first recorded technical event when no E exists. |

**Right censoring:** exact-day Dn requires the entire return calendar date c+n to be source-covered. Do not classify late cohorts as lost. Suppress immature cohort/horizon cells and show eligible/excluded cohort counts. For D1/D7/D30 comparisons on equal maturity, restrict all three to cohort dates with D30 follow-up. Complete calendar tables do not guarantee complete within-day observations under unknown row selection.

**Unequal cohorts:** compute a rate within each cohort. A pooled rate is sum of returner numerators divided by sum of eligible cohort denominators. An unweighted average of cohort rates answers a different question; label it. Show cohort sizes and uncertainty as descriptive sampling summaries only, without assuming the demo selection was random or independent.

**Common-ID method comparison:** first report coverage and exclusions for each anchor method. Then form the intersection of identifiers with all candidate anchors defined and valid and with full follow-up for every method/horizon being compared; use identical event set, observation scope and calendar. Retain each method's own anchor date for within-ID anchor sensitivity. Also show anchor-date agreement/disagreement; a stricter same-date subset answers a narrower question and must be labelled. Because methods shift cohort dates, compare paired per-ID return flags and standardized common eligible windows, not unadjusted rates from unrelated method-specific populations. Do not make the common-ID subset representative by assertion. No such subset or retention was calculated here.

## Session reconstruction protocol — implemented scope and historical proposal

The earlier proposal used E-qualified events. Implemented SQL 18–20 use separate unchanged baseline-v1 O/E/G streams with positive safely converted timestamps, ordered per opaque ID over the entire retained window. Preserve tied events; an inactivity boundary depends only on gaps, not arbitrary peer order. Baseline: new session when gap >30 minutes. Exactly 30 stays in the same sequence. Sensitivity: >15 and >60 minutes on the same input IDs/dates and events. Do not reset at midnight; excluded technical emissions do not bridge E/G gaps, while O deliberately retains all events.

Assign session counts by first observed eligible event date and track carry-in/carry-out sequences. With no lookback beyond the sample, a first sequence is left-boundary-uncertain; the last may be right-boundary-uncertain. For narrower reporting slices, reconstruct on available surrounding context first and then apply assignment rules; where context is missing, flag censoring. Implemented SQL 18–20 include all singleton and potentially boundary-censored sessions in the baseline, superseding the earlier exclusion proposal. SQL 19 implements the separately authorized 15/30/60 sensitivity on identical input within each definition; SQL 20 adds daily 30-minute attribution. O/E/G are different populations, not a matched-ID comparison. It is not proof of the true timeout.

Recorded session_start rows are a separate count. No session ID was found; do not manufacture one from firebase_screen_id, ad_event_id or the nonunique candidate tuple. post_score.time is unusable as a duration proxy. Recorded engagement time and last-minus-first event span measure different constructs and must never be substituted silently.

## Unresolved gates before analytical-layer implementation

1. Approve E/G allowlists and calendar/timezone contract, including UTC boundary sensitivity.
2. Define source-row lineage and ambiguity flags without deleting candidate duplicates.
3. Validate event-specific level/board mapping, 0/31 level semantics, retry/reset handling and attempt pairing.
4. Verify engagement units/accumulation and choose missing-value coverage reporting; do not cap outliers without a rule.
5. Approve cohort-anchor sensitivity and right/left censoring policies; all retention remains uncomputed.
6. Validate monetary currency/scale, price/value/quantity relationship, refunds and transaction identity before ARPU/ARPPU.
7. Accept that the daily 50,000-row sample cannot support a claim about representative app-wide metrics.

Evidence and quality gates: [data dictionary](phase2_data_dictionary.md), [taxonomy](phase2_event_taxonomy.md), [quality report](phase2_data_quality_report.md).


## Daily session metrics — implemented contract (SQL 20)

**Status: Requires Validation.** Implemented 2026-12-07. [SQL 20](../sql/phase2/20_daily_session_metrics.sql) / [CSV 20 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [methodology and validation](phase2_sessionization.md#step-4--detailed-daily-session-metrics-2026-12-07).

Grain: one **activity_date × activity_definition** row, timeout_minutes=30; 114-day reported calendar 2018-06-12–2018-10-03 × three baseline-v1 definitions = 342 rows, 22 columns. Session metrics use the whole reconstructed session attributed to the reported event_date of its earliest timestamp. DAU independently uses qualifying events' reported dates. No UTC-date attribution or midnight session reset is applied.

Ties retain event_count plus MIN/MAX and COUNT(DISTINCT) reported dates. At the first timestamp, choose the minimum reported date deterministically; flag the session ambiguous when that timestamp has more than one distinct reported date. ARRAY_AGG of a STRUCT, ordered by unique grouped timestamp with LIMIT 1 and SAFE_OFFSET(0), preserves the paired date/ambiguity information. This does not discard weighted events. Cross-reported-date means at least two reported dates anywhere in the session, including tied rows.

| CSV field | BigQuery type | Definition and aggregation rule |
|---|---|---|
| activity_date | DATE | Reported session start date for session measures; reported event date for DAU. Calendar key. |
| activity_definition | STRING | Observed / Engagement / Gameplay, unchanged baseline-v1. Key; never pool overlapping definitions. |
| timeout_minutes | INT64 | 30; working convention. Keep as a dimension. |
| daily_active_users | INT64 | Distinct IDs with any qualifying event on this reported date, computed independently. Nonadditive IDs; sum across days is user-days. |
| daily_sessions_started | INT64 | N: sessions attributed to this start date. Additive across dates within one definition/timeout. |
| daily_session_start_users | INT64 | U: distinct IDs with a session starting on date. Sum across dates is start-user-days, not period-distinct IDs. |
| sessions_started_per_dau | FLOAT64 | SAFE_DIVIDE(N, DAU); denominator includes active IDs without a new session start. Recompute from sums for a ratio of sums. |
| sessions_per_session_start_user | FLOAT64 | SAFE_DIVIDE(N, U); distinct start-user denominator. For multi-day unique-ID frequency, CSV20 cannot supply the distinct union. |
| events_in_started_sessions | INT64 | E: all retained events in sessions starting on date, including subsequent reported dates. Additive start-attributed total; not events emitted that day. |
| events_per_started_session | FLOAT64 | SAFE_DIVIDE(E, N); aggregate as SUM(E)/SUM(N). |
| total_started_session_span_seconds | FLOAT64 | T: sum of complete spans of sessions starting on date. Additive by start date; not activity time inside the calendar day. |
| mean_session_span_seconds | FLOAT64 | SAFE_DIVIDE-equivalent AVG span = T/N. Aggregate as SUM(T)/SUM(N), or weight daily means by N. |
| median_session_span_seconds | FLOAT64 | APPROX_QUANTILES(span,100)[50], session-weighted within day. Do not average to obtain period median. |
| p90_session_span_seconds | FLOAT64 | Approximate session span P90. Cannot reconstruct pooled quantile from daily values. |
| p95_session_span_seconds | FLOAT64 | Approximate session span P95. Cannot reconstruct pooled quantile from daily values. |
| single_event_sessions | INT64 | S: SUM(event_count)=1. Additive by session start date; included in all baselines. |
| single_event_session_share | FLOAT64 | SAFE_DIVIDE(S,N); aggregate as SUM(S)/SUM(N). |
| zero_span_sessions | INT64 | Z: span=0; may include multiple tied events. Additive by start date. |
| potentially_boundary_censored_sessions | INT64 | B: first OR last observed session per definition/ID over the whole source period, not first/last session of each day. Additive by start date. |
| potentially_boundary_censored_share | FLOAT64 | SAFE_DIVIDE(B,N); potential missing context, not proven truncation. Aggregate as SUM(B)/SUM(N). |
| cross_reported_date_sessions | INT64 | C: at least two distinct reported dates anywhere in the session (MIN date != MAX date). Additive by start date; share SUM(C)/SUM(N). |
| ambiguous_start_date_sessions | INT64 | A: more than one distinct reported date at the first timestamp. Earliest reported date breaks the tie; additive by start date. |

**NULL and zero contract:** for a source-covered date without sessions, session counts and totals are 0; undefined session-denominator ratios, means and quantiles remain NULL. With DAU>0 and no starts, sessions_started_per_dau=0; with DAU=0 it is NULL. CSV empty numeric cells represent NULL. In actual CSV 20 every day has starts; the empty-day paths are checked structurally and synthetically. Coverage filling does not establish full capture of real activity.

**Power BI aggregation contract:** sum session counts, start-attributed events, span totals and diagnostic counts across dates only within the selected activity definition/timeout. Recompute ratios/shares from their intended numerators and denominators. A session-weighted mean uses starts as weights; an equal-date mean daily span answers a different question. A ratio using summed DAU counts session starts per active user-day; a mean daily ratio weights dates equally. Neither is sessions per period-distinct user. Do not sum daily unique users to recover distinct IDs; do not sum overlapping O/E/G; do not average daily quantiles to recover period quantiles. No full-period distinct-union or re-quantiling capability is present in this aggregate CSV.

**Interpretation contract:** events_in_started_sessions is not events actually registered on that day. total_started_session_span_seconds is not calendar-day activity time or recorded engagement time. All singleton and potential-boundary sessions are included; first/last flags refer to the full retained stream, not each day. daily_session_start_users≤DAU and ≤starts, but starts≥DAU is not required. Date attribution, 30-minute working convention, approximate quantiles, unknown timezone/source selection and Requires Validation status must remain visible in future dashboard labels. No Power BI file is created by this contract.

**Observed diagnostics:** cross-date sessions O/E/G=311/231/226 (0.345053%/0.305543%/0.300268%); ambiguous first timestamps=0/0/0. Weighted period means reconcile to CSV18, daily DAU to CSV16; these checks do not establish behavioral validity. Historical F22–F29 and SQL/CSV18–19 remain unchanged.


## Daily Recorded Engagement Time — implemented contract (SQL 21)

**Status: Requires Validation.** [SQL 21](../sql/phase2/21_daily_engagement_time.sql) / [CSV 21 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence); [methodology and validation](phase2_sessionization.md#step-5--recorded-engagement-time-analysis-2026-12-07).

Grain: one reported activity_date row, complete 114-day calendar, 27 columns. Baseline user_engagement only; existing CSV13/14 finds the parameter nowhere else and only in INT64. Observed DAU independently includes all eligible event types. IDs are opaque and untrimmed; NULL/blank IDs are excluded. There is no session attribution or session-level engagement calculation.

A correlated SELECT AS STRUCT aggregates matching parameter records inside each source row without multiplying events. Eligibility uses matching-key count=1 and nonnegative INT64. Missing key, present but unsuitable value and genuine zero stay separate. Prior typed-slot/no-conflict audit is an explicit dependency; the new query does not certify fresh STRING/FLOAT/DOUBLE conflict absence. user_days aggregates valid values by ID×date before daily totals and user-day quantiles. Diagnostic thresholds apply strictly to individual event values, not to summed user-day values.

| Field | Type | Meaning |
|---|---|---|
| activity_date | DATE | Reported event_date; full calendar key. |
| observed_dau | INT64 | Distinct eligible opaque IDs with any event on date, independent of user_engagement. Sum across dates is active user-days. |
| user_engagement_events | INT64 | Retained baseline event rows, including missing/invalid parameter rows and duplicate candidates. |
| valid_engagement_events | INT64 | Exactly one matching parameter key with nonnegative INT64; zero included. Prior CSV13/14 establishes sole INT64 type/no conflicts. |
| missing_engagement_parameter_events | INT64 | No engagement_time_msec key in the user_engagement row. |
| invalid_engagement_parameter_events | INT64 | Key present but repeated, INT64 NULL/non-INT-only, or negative. Does not erase the source event from UE counts. |
| zero_engagement_events | INT64 | Valid INT64 equals 0. |
| positive_engagement_events | INT64 | Valid INT64 strictly >0. |
| engagement_reporting_users | INT64 | Distinct IDs with at least one valid value on date, including zero; summed dates are reporting user-days. |
| positive_engagement_users | INT64 | Distinct IDs with at least one positive value on date; sum is positive user-days. |
| reporting_user_coverage | FLOAT64 | SAFE_DIVIDE(reporting users, Observed DAU). |
| total_recorded_engagement_time_msec | INT64 | SUM of valid values after ID-day aggregation. INT64 known subtotal; NULL when there are no valid values. |
| total_recorded_engagement_time_seconds | FLOAT64 | SAFE_DIVIDE(msec subtotal,1000); conversion convention, not proof of units or active time. |
| recorded_engagement_seconds_per_dau | FLOAT64 | Known seconds subtotal / all Observed DAU on date; not imputed time of nonreporters. |
| recorded_engagement_seconds_per_reporting_user | FLOAT64 | Known seconds subtotal / reporting users on date. |
| recorded_engagement_seconds_per_valid_event | FLOAT64 | Known seconds subtotal / valid event count on date. |
| median_daily_recorded_engagement_seconds_per_reporting_user | FLOAT64 | Approximate median of summed valid ID-day seconds, one weight per reporting ID; valid zero included. |
| p90_daily_recorded_engagement_seconds_per_reporting_user | FLOAT64 | Approximate P90 of reporting ID-day totals. |
| p95_daily_recorded_engagement_seconds_per_reporting_user | FLOAT64 | Approximate P95 of reporting ID-day totals. |
| max_daily_recorded_engagement_seconds_per_reporting_user | FLOAT64 | Exact maximum reporting ID-day total converted to seconds; no clipping. |
| valid_engagement_events_over_60_seconds | INT64 | Valid event values strictly >60×1000 msec, before ID-day summation; diagnostic count. |
| valid_engagement_events_over_300_seconds | INT64 | Valid event values strictly >300×1000 msec, before ID-day summation; diagnostic count. |
| valid_engagement_events_over_1800_seconds | INT64 | Valid event values strictly >1800×1000 msec, before ID-day summation; diagnostic count. |
| recorded_engagement_time_msec_over_60_seconds | INT64 | Sum of those event values in msec; 0 if valid reporting exists but no exceedance, NULL if no valid values. |
| recorded_engagement_time_msec_over_300_seconds | INT64 | Sum of those event values in msec; 0 if valid reporting exists but no exceedance, NULL if no valid values. |
| recorded_engagement_time_msec_over_1800_seconds | INT64 | Sum of those event values in msec; 0 if valid reporting exists but no exceedance, NULL if no valid values. |
| negative_engagement_parameter_events | INT64 | Additional count of user_engagement rows with at least one negative matching INT64 slot; invalid baseline values. |

**NULL contract:** with no valid values, recorded totals, threshold time subtotals, time ratios, user-day quantiles/max remain NULL; corresponding counts=0. Missing/invalid counts may still be positive. Coverage=0 if DAU>0 and no reporters, NULL if DAU=0. All-zero valid reporting is different: reporting count>0, time totals/ratios/quantiles=0. No exceedance with valid reporting gives threshold amount=0. CSV numeric blanks mean NULL. All 114 observed days have valid values; empty/no-valid paths are structurally and synthetically checked.

**Power BI rules:** sum event counts, user-day counts explicitly labelled as such, and known msec/seconds subtotals across dates. Retain valid/missing/invalid counts and eligible-date coverage; an incomplete subtotal is not a full active-time estimate. Compute coverage=SUM(reporting user-days)/SUM(Observed active user-days), seconds/DAU=SUM(seconds)/SUM(DAU), seconds/reporting user-day=SUM(seconds)/SUM(reporters), seconds/valid event=SUM(seconds)/SUM(valid events), using the same eligible dates. Equal-date daily means are distinct estimands. Do not sum users into period-distinct IDs or average daily quantiles into a pooled median/P90/P95. MAX of daily user-day maxima remains a maximum user-day, not a maximum event or person-period total. Threshold sets overlap; event shares use total valid events and time shares use the matching valid subtotal. No automatic clipping or threshold filtering.

**Semantic limits:** Recorded Engagement Time is the registered parameter subtotal under a /1000 conversion convention. Units, accumulation, overlap and foreground behavior are not independently established; source selection and timezone are unknown. Do not call it exact active time, divide it by Gameplay Session Span, or infer session-level engagement. No period median, period-distinct reporting audience, retention, funnel, revenue or causal conclusion is produced. Large values remain evidence for semantic review rather than deletion.

**Measured checkpoint:** 39058795809 msec (10849.6655025 hours); 1358951 valid, 7 missing, 7 zero, 0 invalid/negative events; 53741 reporting user-days versus 59037 active user-days. Mean daily coverage=93.983294%, ratio-of-sums coverage=91.029354%. Daily user max=86400.396 seconds, retained. See F34–F37 and the methodology for all extrema/threshold contributions and 1974 checks.


## Phase 2.5 final validation and Power BI handoff

[Final validation and Power BI contract](phase2_engagement_sessionization_validation.md) records 15220 local assertions (all PASS), separate technical/consistency/measurement/representativeness assessments, expected/actual/difference reconciliation, 55 synthetic assertions, complete type maps and proposed DAX measures for CSV18–21. No SQL/CSV changed and no warehouse queries/Dry Runs were made in this close.

Frozen snapshot boundaries: CSV18 full-period O/E/G at30; CSV19 full-period O/E/G×15/30/60; CSV20 daily30 only; CSV21 daily Observed/user_engagement-only Recorded Engagement Time. Activity definitions and timeout scenarios overlap and must not be pooled. CSV18/19 do not support date slicing; CSV20 arbitrary date ranges select whole start-attributed sessions and retain original full-period flags. CSV21 date ranges select reported-date emissions, not verified foreground-time intervals. Daily user sums are user-days, not distinct ID unions; daily quantiles cannot recover pooled quantiles. Missing unknown time remains NULL/BLANK; zero is retained.

Readiness remains Requires Validation for session counts/frequency/span and Recorded Engagement Time. Prior structural/type audits are snapshot dependencies, not guarantees on future data. The recommended DAX is a reviewed template contract, not an executed Power BI deliverable. No new F38 finding, retention, funnel, revenue, session-level engagement, Power BI file or commit/push was created.


## Phase 2.6 Step 2 — Shared First Observed Activity cohort contract

Implemented 2026-12-08 in [SQL23](../sql/phase2/23_cohort_construction.sql) / [CSV23](../data/processed/phase2/23_cohort_construction.csv); [cohort methodology and full Power BI contract](phase2_cohort_methodology.md#step-2--cohort-construction-2026-12-08). **Cohort construction Completed; retention interpretation Requires Validation.** No D1/D7/D30 return counts, retention rates or matrix have been calculated. This contract selects the common O-based cohort for Phase2.6; earlier proposed E-based acquisition anchors are not implemented and do not govern these cohorts. Observed, Engagement and Gameplay definitions/allowlists are unchanged.

- **Population and anchor:** exact non-NULL/nonblank user_pseudo_id with valid reported event_date in 2018-06-12–2018-10-03; minimum date across all recorded event types in the full available sample. No valid timestamp, first_open or first-touch requirement. Date is not assumed UTC; anchor is not a confirmed installation/acquisition date. Valid IDs are not trimmed/merged.
- **Construction:** first group ID × date with LOGICAL_OR O/E/G flags; then assign one minimum O date per ID and reduce to one membership row per ID. The same members, anchor and cohort_size apply to all three return activity definitions. No separate E/G acquisition cohort and no later activity-based reassignment.
- **D0:** distinct common-cohort members with corresponding O/E/G flag on cohort_date. D0 Observed equals cohort_size by construction. E/G may be absent on D0; absence is not failed return. O/E/G overlap, so their counts cannot be summed as users.
- **Maturity:** available_followup_days = DATE_DIFF(2018-10-03, cohort_date, DAY); flags require cohort_date+N <=2018-10-03 for N1/7/30, inclusive. Range0..113; October3 has0 follow-up; September3 exactly qualifies for D30. Flags are calendar eligibility, not observed returns or validated complete behavioral capture.
- **Output and model:** one unique non-NULL cohort_date row,114 rows. DATE→Date; counts/follow-up INT64→Whole Number; flags BOOL→Boolean. cohort_size/D0 counts sum across disjoint cohorts; full-period O/E/G user-days and source events sum across cohorts but do not describe activity on cohort_date and cannot be activity-date sliced. available_followup_days and flags are not additive user counts. A date-dimension filter here selects entry cohorts; CSV23 cannot supply return numerators or a retention matrix.
- **Future rate safeguards:** common membership denominators may be filtered by maturity, never replaced with D0 E/G populations; future return numerators must use the corresponding definition/calendar/horizon. Do not sum a denominator repeated across ages/definitions or average cohort rates. Source selection, left truncation, identity and reported-timezone limitations persist. No PowerBI file or DAX execution is delivered.


## Phase 2.6 Step 3 — Classic exact-day retention contract

Implemented 2026-12-08: [SQL24](../sql/phase2/24_cohort_retention.sql), [cohort CSV24 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [local summary CSV24](../data/processed/phase2/24_cohort_retention_summary.csv); [full methodology/Power BI contract](phase2_cohort_methodology.md#step-3--classic-exact-day-d1d7d30-retention-2026-12-08). **Calculation Completed; substantive interpretation Requires Validation.** Earlier Step1/2 statements that rates were uncomputed describe their checkpoints; this section governs current calculations. Step4 Retention Matrix is not started.

- **Common membership:** unchanged SQL23 all-event First Observed Activity, valid exact ID/reported date, ID-day LOGICAL_OR, earliest date over full available2018-06-12–2018-10-03 sample. Same cohort_size for O/E/G; E/G on D0 is never a denominator condition. All allowlists/filters preserved.
- **Numerator:** distinct common-cohort IDs with qualifying O/E/G activity exactly on cohort_date+N, N1/7/30; per-ID-day flags prevent duplicate emission inflation. Activity on D6/D8 does not qualify as D7; missing D1 does not bar D7. This is not rolling/cumulative or continuous-survival retention; no cross-horizon monotonicity requirement.
- **Denominator and NULL:** common cohort_size when target_date<=2018-10-03. Mature no return =>0 numerator/rate; immature=>NULL numerator/rate. CSV numeric blank→PowerBI BLANK, never automatic zero. Flags express calendar maturity, not complete behavioral capture.
- **Scenario A horizon_specific:**113/107/84 mature cohorts,15,079/14,494/11,782 IDs for D1/D7/D30; population changes between horizons.
- **Scenario B common_d30:**same84 cohorts through2018-09-03 and11,782 IDs across all horizons/definitions. It overlaps A; scenarios must not be pooled. D30 results match by construction.
- **Weighted vs mean:** SUM(retained_users)/SUM(cohort_size) weights eligible IDs; AVG(cohort retention_rate) weights eligible daily cohorts equally, including mature zero-return cells. Rates nonadditive. Do not average summary rows or sum denominators across horizons/definitions/scenarios.
- **Model:** cohort fact key(cohort_date,day_n,activity_definition),1,026 rows; DATE/INT64/STRING/BOOL/nullable INT64/nullable FLOAT64. Summary key(maturity_scenario,activity_definition,day_n),18 rows; counts Whole Number, rates Percentage. One definition/horizon/scenario plus maturity and cohort-date filters must govern both sums. Target-date filters have a different role and change selected cohorts. Summary has no cohort-date grain and cannot be arbitrary-date sliced. Full type/additivity/null/filter mapping is in methodology; no PowerBI artifact or DAX execution.
- **Limits:** observed-sample recorded-event returns, not installation retention, permanent departure or causal effects. Unknown selection, obfuscation, identity, reported timezone, left truncation and right censoring persist; semantic readiness remains Requires Validation. No Step4 matrix is built.


## Phase 2.6 Step 4 — Daily exact-day matrix D0–D30

Implemented2026-12-08: [SQL25](../sql/phase2/25_retention_matrix.sql), [long CSV25 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [local curve summary](../data/processed/phase2/25_retention_curve_summary.csv); [full Step4 methodology/PowerBI contract](phase2_cohort_methodology.md#step-4--daily-retention-matrix-d0d30-2026-12-08). **Implementation Completed; substantive interpretation Requires Validation. Step5 not started.** This extends SQL24 only from ages1/7/30 to every integer0..30; events/filter/user-day/anchor/common-membership/allowlists/calendar/exact-day/maturity rules are unchanged. Earlier no-matrix statements describe earlier checkpoints.

- **D0:** Day-zero Activity Coverage, not return after entry. O100% by construction; E/G have actual coverage with the same all-O cohort denominator, never normalized to100% or conditioned on E/G D0.
- **Grid:**114 cohort dates×31 ages×3 definitions=10,602 unique long rows; key(cohort_date,day_n,activity_definition), same8-field schema as CSV24. is_mature iff target_date=cohort_date+day_n<=2018-10-03. Mature no qualifying activity=>0 numerator/rate; immature=>NULL/BLANK. There are9,207 mature and1,395 immature cells.
- **Summary:**186 rows, key(scenario,definition,age). horizon_specific uses114−age mature dates; common_d30 keeps84 dates through2018-09-03 and11,782 IDs at every age/definition. Local generation only; all overlapping CSV24 rows/summaries reconcile. Classic exact-day curves may rise locally; no monotonicity rule or interpretation as continuous survival/permanent departure.
- **PowerBI:** long fact DATE/INT64/STRING/BOOL/nullableINT64/nullableFLOAT64; numeric day_n sorting; cohort_date entry role versus target_date activity-date role. cohort_size repeats93 times per cohort and may be summed only under one age/definition and matched maturity/cohort filter. Rates nonadditive; weighted=SUM(retained)/SUM(eligible cohort_size), mean-cohort=equal-cohort average under the same eligible rows. Reject ambiguous age/definition/scenario totals; keep immature BLANK distinct from mature0. Summary has no cohort-date grain for arbitrary cohort slicing.
- **Visual contract:** matrix rows=cohort_date, columns=numeric day_n, values=weighted rate, single definition/scenario; tooltip numerator/denominator/target/maturity. Blanks neutral, maturezeros visible, consistent documented color scale; D0 clearly labelled coverage. Curves use numeric age, O/E/G series and common_d30 primary; horizon-specific charts expose changing denominators. No smoothing/forced monotonicity. Reviewed guarded DAX template and full conditional-formatting/total-context requirements are in methodology; no PowerBI file/execution.
- **Analysis limits:** local peaks, early/late calendar-group gaps and cohort-size correlations are descriptive selected-sample statistics. Unknown selection, obfuscation, incomplete capture, reported timezone, identity and censoring remain; no installation-retention, churn, causal or population claim. No Step5 sensitivity analysis is initiated.


## Phase 2.6 Step 5 — Anchor sensitivity contract

Implemented2026-12-08 in [SQL26](../sql/phase2/26_retention_sensitivity.sql), [aggregate CSV26](../data/processed/phase2/26_retention_sensitivity.csv), [local comparisonCSV](../data/processed/phase2/26_retention_sensitivity_comparison.csv); [full Step5 methodology](phase2_cohort_methodology.md#step-5--retention-sensitivity-cohort-anchors-2026-12-08). **Calculation Completed; interpretation Requires Validation. C reported First Observed Activity remains baseline. Step6 not started.**

A=reported date at earliest valid first_open timestamp, minimum valid tied date; UTC sensitivity uses same timestamp UTC date. B=UTC date of earliest valid first-touch, min/max consistency and absolute-inversion diagnostics; no install claim/repair. C=earliest valid reported activity date, or earliest valid eventUTC date in explicitly UTC-specific sensitivity. Anchors are calculated over all available source history before eligibility windows, never re-anchored to interior dates. O/E/G allowlists and common return definitions/exact-day D1/D7/D30/user-day uniqueness unchanged; E/G D0 is not a denominator condition.

Reported A/C native/paired window2018-06-12–2018-10-03; no reported B without known timezone conversion. Primary UTC window2018-06-13–2018-10-02, anchor in-window and anchor+N<=end; this conservative convention excludes edge-adjacent dates but does not establish full capture. Separate UTC_boundary_diagnostic usesJune12–October3 with no completeness assurance. SQL22 provisional B maturity is not the strict-UTC denominator. All source dates/invalids/outside anchors remain diagnosed, not silently deleted.

Native=each anchor's mature eligible IDs. Pairwise=both anchors mature atN within the pair/basis. Three-way=all threeUTC anchors mature; not interchangeable with pairwise. Matched=pairwise plus equal dates, which implies identical return sets/rates. Calendar_common=same IDs mature reported/UTC for the same anchor rule; contrast dates consistently within each basis. Only B_quality removes IDs with any absolute touch-after-event inversion; native retains them. Mature no return0; zero-denominator rateNULL (not0).

CSV26 long key(basis,scenario,group,anchor,definition,N),288 rows;10 metric fields plus inversion-ID diagnostic and a single aggregate JSON metadata payload. Comparison key(type,basis,group,definition,N),117 locally derived rows. Native/common signed and absolute pp gaps, relative gaps only with nonzero reference, eligible-population exclusions and ordered decomposition NL−NR=(NL−CL)+(CL−CR)+(CR−NR) are retained. Components are arithmetic contrasts, not causal effects. Rates/overlapping populations/distinct dates are nonadditive across rows; one valid comparison context required. No PowerBI files, Step6 or infrastructure changes.


## Phase 2.6 final validation contract (2026-12-08)

**Phase2.6 Completed for local technical validation/documentation; retention semantics remain Requires Validation.** [Final validation](phase2_cohort_retention_validation.md) and its Power BI Data Contract control the consolidated import, context and aggregation rules. [Methodology](phase2_cohort_methodology.md#step-6--final-validation--documentation-2026-12-08) records acceptance. Earlier preparation statements remain historical.

- **First Observed Activity (C reported):** minimum valid reported date over any recorded event for the exact nonblank pseudonymous ID in available history; not confirmed installation/acquisition. Shared O membership for all O/E/G numerators; no E/G D0 activity eligibility rule.
- **Day-zero Activity Coverage:** qualifying recorded IDs on cohort date / all O-based cohort IDs. O=100%; E/G may be below100%. D0 is not post-entry retention and must not be normalized to E/G-active members.
- **Classic exact-day recorded retention:** qualifying recorded IDs exactly on anchor+N / IDs eligible under the named anchor, calendar, horizon and population rule. One contribution per ID-day. Non-monotone values are allowed; zero qualifying recorded return is not proven inactivity/churn.
- **Maturity:** target date falls inside the declared observation window and anchor is eligible. Mature zero stays zero; immature numerator/rate is NULL/BLANK. Calendar maturity does not establish complete capture.
- **Weighted retention:** SUM(retained)/SUM(eligible) over disjoint selected cohorts for one definition/age/anchor/basis/scenario. **Mean cohort retention:** arithmetic mean of per-cohort retained/eligible, including maturezero, excluding immature. Do not average summary rates or reconstruct mean cohort rates from SQL26 aggregates.
- **Population rules:** horizon_specific changes maturity membership by N; common_d30 fixes 84 C cohorts/11,782 IDs through2018-09-03. SQL26 native, pairwise, three-way, matched, calendar-common, no-inversion and boundary contexts overlap and must be filtered separately.
- **Calendars:** reported unknown timezone; SQL26 UTC anchor/return both UTC; strict UTC2018-06-13..2018-10-02 versus separately labelled edge-inclusive diagnostic2018-06-12..2018-10-03. SQL22 B provisional calendar-maturity is not strict UTC eligibility.
- **Difference units:** rate stored as fraction; pp=100×(left−right); relative=(left−reference)/reference, NULL if reference zero/NULL. Ordered population/anchor/calendar decomposition is an accounting identity, not causal attribution.

Validation outcome: **322 PASS /0 FAIL /7 NOT VERIFIED /3 NOT APPLICABLE** in the new register. F44–F55 arithmetic and existing summaries reproduce; raw identity/membership, source completeness and semantic validity remain outside independent aggregate verification. Power BI templates are preliminary and **not tested in Power BI**. No new BigQuery execution or changes to metric semantic readiness.


## Phase 2.7 — Preliminary funnel definitions (Step 1, 2026-12-08)

Authority: [Funnel Definition & Feasibility](phase2_funnel_methodology.md). Methodological proposals only; no SQL27, sequence extraction or conversion calculation. Existing Level Starts/Completions remain Ready for recorded-emission counts. **Gameplay Funnel Conversion remains Blocked** for matched attempts; first-only ID-level recorded paths are separate Requires Validation candidates.

| Proposed measure | Numerator / denominator / grain | Current status |
| --- | --- | --- |
| Recorded-open activation path | eligible first_open IDs with later explicit start of either mode within W / eligible first_open IDs; first entry per ID | Requires Validation; true acquisition/install activation Blocked |
| Observed→Gameplay recorded path | eligible first-O-timestamp IDs with strictly later G before entry+W / eligible first-O entries; optional O→E\G→G requires separate later E\G stage | Requires Validation; entry-already-G explicitly diagnosed |
| Normal recorded level1→2 path | nested IDs with start1→complete1→start2 within fixed entry window / eligible first start1 IDs | Requires Validation; numerical levels are not validated mastery/progression |
| Normal same-level recorded path | eligible first Normal-start IDs with later completion at the entry level / eligible first Normal-start IDs with usable level | Requires Validation; replays may intervene, not initial-attempt success |
| Quickplay same-board-label recorded path | eligible first Quickplay-start IDs with later completion at exact entry board label / eligible first Quickplay-start IDs with usable board | Requires Validation; board is not attempt ID |
| Attempt outcome distribution | disjoint confirmed outcomes among uniquely identified eligible attempts | Blocked; start/boundary/terminal semantics and one-to-one linkage not established |
| Retry/recovery episodes | linked failure→retry→new start→completion episodes / eligible failed episodes; nested step denominators | Blocked at attempt level; weaker ID-level sequence Requires Validation |
| Unordered recorded G/O presence | period-distinct G IDs / period-distinct O IDs under same source/identity contract | Feasible descriptive share from SQL17; neither ordered funnel nor activation |
| Emission ratio B/A | count event B rows / count event A rows in same declared source scope | Feasible descriptive arithmetic; may exceed1; never user/attempt conversion |

**Shared proposed rules:** closed ordered prefix counts Sj use one first-entry population D and one fixed elapsed deadline; overall=|Sj|/|D|, step=|Sj|/|S(j−1)|. Prefix counts are nested only for the same closed population and predicates. Zero denominator→NULL. Missing intermediate stages are not imputed. Open/unordered/direct/recurrent/cross-mode/cross-level alternatives must have separately named grains and denominators; marginal unique-ID ratios do not establish matched-user membership.

**Clock and maturity proposal:** integer-microsecond UTC durations; event_date retained as reported calendar label. Provisional UTC eligibility [2018-06-13,2018-10-03), conservative rather than complete-capture proof. Choose entry from full retained history before eligibility filtering; require t0+W≤exclusive window end and strict successors t0<t1<…<t0+W. Deadline event excluded under proposed half-open rule. W hypotheses:24h/7days for activation/O→G;7/30days for level progression;30min/2h/24h for mode paths and episode diagnostics. No window is empirically validated. Report horizon-specific versus common-largest-W populations separately; immature entries unavailable, mature no-path is not actual failure/churn.

**Ambiguity and interpretation:** timestamp ties are simultaneous unordered bundles; preserve multiplicity/duplicate candidates, never invent lexical order. Repeated starts/retry/reset do not automatically identify new attempts or terminal outcomes. Missing/conflicting content, unmatched outcomes and multiple possible assignments remain explicit unknowns. level_end is not automatically success; level_up/completed_5_levels are not extra completions; post_score/use_extra_steps have no validated mode/attempt linkage. firebase_screen_id is not session ID. Source sampling, identity/obfuscation, incomplete capture, censoring and semantic uncertainty remain.

The [Step2 plan](phase2_funnel_methodology.md#8-proposed-step-2--event-sequence--parameter-validation) specifies sequence/joint-parameter/identity/outcome checks that need future BigQuery authorization, and semantic evidence that BigQuery alone cannot provide. No funnel business target, bottleneck or new finding is established. Step1 execution: **0 BigQuery SELECT,0 Dry Runs,0 bytes processed**; no existing SQL/CSV changes, commit/push or Step2 execution.


## Phase2.7 Step2A — Conditional level identity contract (2026-12-08)

[CSV27 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence), [full results](phase2_level_identity_preparation.md#executed-step2a-results-and-completed-offline-validation), [complete validation registry — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence). These results supersede Step1's unmeasured level/name joint coverage only within SQL27 scope; other sequence/attempt gates remain open.

- **Key coverage:** source event has ≥1 record of the named key, irrespective of NULLs/conflicts. **Non-null coverage:** ≥1 populated slot among that key's records. **Technical-valid numeric coverage:** exactly one key/slot and finite integral representable numeric value under declared normalization. **Technical-valid name coverage:** one STRING slot/key, nonblank, original value unchanged. **Joint** applies both key-specific predicates to the same event. Each fraction uses all source events of the declared event type, not only observed keys.
- Observed selected denominator511,802; level key/non-null/valid510,530; name key/non-null/nonblank/valid and joint key/non-null/valid462,309. Equality is observed, not definitional. No technical anomalies found in inspected fields;0/31 retained. Missing parameter is not a failed funnel stage.
- **Mapping ambiguity:** determinant has >1 observed counterpart among joint-valid rows within one event/pool/period/representation. Affected-event share=events belonging to ambiguous determinants/joint-valid events, separately per direction; OR-union avoids double counting. Positive-population zero ambiguity is a measured0; empty joint-valid population yields unavailable/not-applicable FD, never an asserted0%.
- Core six-event pool209,626 joint-valid, context nine-event pool462,309;32 levels/names/pairs each, both directions one-to-one in raw/normalized observed data. All joint-valid levels use DOUBLE. All48,216 INT64-level observations lack names; five additional DOUBLE completion rows also lack names. Raw=normalized therefore does not empirically establish cross-storage name identity. Never apply the observed map to unnamed rows as validated imputation.
- **Temporal set diagnostic:** compare same determinant's counterpart sets with its previous observed month; report gaps relative to the previous calendar month.6,020 rows,4,788 comparisons,0 changes; eight gap flags for level_fail11/22 August versus June. Missing July mappings unknown. Set change would be observation evidence, not proof of renaming; unchanged observed sets are not proof of globally stable identity.
- **Linkage readiness:** normalized numeric level is a technically usable candidate content attribute, subject to mode/time/repeat/missingness validation. It is not attempt ID or globally verified level ID. Requiring a name selects the DOUBLE-only subset and excludes8,750 Normal starts; disclose eligibility/sensitivity. No event/attempt matching or funnel conversion implemented; Requires Validation/Blocked statuses unchanged for their substantive meanings.

Full validation:191,866 PASS/0 FAIL/9 NOT VERIFIED/4 NOT APPLICABLE; typed lossless registry and12 regression tests preserve expected/actual/source. Historical execution one SELECT,948,401,168 processed/948,961,280 billed bytes. This recovery added0 SELECT/0 DryRuns/0 processed bytes. No SQL/CSV/infrastructure changes or Step2B. F56/F57 are conditional descriptive findings; F01–F55 unchanged.

## SQL28A — Observed board/screen coverage and mapping metrics (2026-12-08)

[Validated evidence](phase2_board_screen_identity_preparation.md#sql28a--observational-execution-and-full-offline-validation-2026-12-08),[full registry — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence),F58/F59 in cumulative report. SQL28A completed observational execution only; exact user-scoped pipeline remains BLOCKED / NOT VERIFIED.

- Key coverage=source events containing a key/T; non-null coverage=source events with any occupied value slot/T; technically-valid coverage=events passing original duplicate/slot/nonblank/safe-numeric rules/T. Joint coverage uses simultaneous per-record predicates,not equal marginals. Here ID/class joint-key5,569,876 but joint-valid5,187,551 of5,697,343 events.
- FLOAT/DOUBLE normalization remains finite,integral,abs<=2^53−1; exact INT64 retains full signed range.382,325 DOUBLE records are ineligible under this rule;822 DOUBLE eligible. This is conservative normalization eligibility,not a blanket source-corruption finding. Negative IDs retained; zero not observed. Normal/Quickplay/unknown valid shares30.296962%/93.751972%/93.594700% are descriptive recorded-event coverage,not conversion.
- Board coverage100% on selected Quickplay events; joint board/ID-valid1,268,932 of1,353,499. The S/M/L cardinality3 is observed only on the joint subset. Full board-value distribution among missing-ID records is NOT VERIFIED by A.
- Raw versus normalized FD uses the same technically-valid population and exact weighted pair bridge. Typed IDs may collapse without conflict. ID→class holds conditionally on observed joint-valid scopes; reverse class→ID does not. ID→board fails for529 of297,508 pooled joint-valid IDs,affecting13,307 events. Determinant ambiguity share=ambiguous determinants/distinct determinants; affected-event share=events attached to ambiguous determinants/joint-valid events. Neither is user/attempt conversion.
- Strict G06/G07 equality predicates remain recorded FAIL where applicable. G06-rel/G07-rel separately test ID-valid=joint-valid for joint-only lookup; counterpart-only events do not contribute to original joint relations. This conditional eligibility is not FD,JOIN safety,source immutability or user-scope proof.
- Monthly comparison grain=observed determinant×month×relation×direction×representation×event/family. Previous-observed month may skip calendar months. ID→class changed sets0 among20/192/521 family comparisons; ID→board3/192. These are aggregate counterpart-set diagnostics,not renaming,session identity or ordered transitions.

A's57,272,473 output rows repeat scoped/represented metrics; they must not be added as source event mass. All user-dependent A/D fields remain unavailable rather than0. No user counts,global uniqueness across users,attempt/session identifiers or conversion metrics were computed. Cross-query/source version equivalence remains NOT VERIFIED.


## SQL29 — Recorded first-open activation (2026-12-14)

Implemented/executed recorded-ID metric; technical calculation VERIFIED, real acquisition/behavioral interpretation Requires Validation. Does not supersede the blocked Gameplay Funnel Conversion matched-attempt contract. [Full contract/results](phase2_recorded_open_activation.md), F60–F62, CSV29.

Entry=earliest valid first_open across source history; exact nonblank ID, exclude IDs with invalid open timestamps. UTC entry interval [2018-06-13,2018-10-03), W=24h/168h; mature if entry+W<=upper endpoint. Activation=at least one level_start/level_start_quickplay with strictly entry<t<entry+W, first such event determines delay. Each ID contributes once per horizon; intervening/repeated events allowed; ties do not activate and are reported separately. Horizon-specific denominators differ.

Activation rate=A/N; recorded drop-off=(N−A)/N; zero N→NULL. Min/mean/max delay seconds among activated IDs only; not active time or percentiles. 24h N/A=4159/3435, rate82.591969%, drop17.408031%; 168h N/A=3921/3296, rate84.060189%, drop15.939811%. First-open population4319; boundary101; immature59/297. Do not average horizon rates, sum repeated source totals, derive additional late activations from unmatched populations or call nonactivation abandonment. Earlier G/repeated-open/tie diagnostics are overlapping eligible subsets, not exclusion categories. No true installation, attempt, revenue, person or representative-product interpretation follows.


## SQL30 — Common-mature and stratified activation (prepared 2026-12-14)

SQL29 accepted COMPLETE. [SQL30 definitions](phase2_common_population_activation.md) preserve SQL29 semantics and restrict both horizons to entry+7d<=UTC upper bound. Expected denominator3921; earlier-G1870, no-recorded-earlier-G2051, pending execution reconciliation. Per stratum A24⊆A7⊆N; incremental=A7−A24, gain_pp=100×incremental/N; drop-off_h=(N−Ah)/N. Zero denominator→NULL. Exact continuous median/P75/P90/P95 seconds among activated IDs only, NULL-excluding linear interpolation. Quantiles are nonadditive. All-row overlaps disjoint strata; do not sum all three rows. Absence of recorded earlier G does not establish a new user; observational differences are not causal. Query/test/Dry Run preparation only; no metric values computed or new finding.


## SQL30 executed common-population activation — 2026-12-16

Technically VERIFIED recorded-data calculation; [results/method](phase2_common_population_activation.md), F63–F65. N3921; A24=3229; A7=3296; incrementalI67. Absolute count gainI; absolute rate gain100I/N=1.708748pp; relative gainI/A24=2.074946%; conditional late activationI/(N−A24)=9.682081%. Undefined denominators yield NULL. Relative gain is not a percentage-point change; conditional late activation uses only24h nonactivators. Recorded drop-off17.648559%/15.939811%. No-earlier-G2051 and earlier-G1870 partition the denominator, not confirmed new/existing users. Quantiles exact continuous conditional on activated IDs; no averaging stratum percentiles. F63–F65/report preserve full stratum values and quantiles.31 validation checks PASS; no causal/acquisition/abandonment or attempt claim. Narrow activation ready for closure after review; gameplay path requires separate preparation/authorization.


## SQL31 — Prepared Normal recorded same-level paths (2026-12-16)

SQL29–30 accepted COMPLETE within documented scope. [SQL31 definitions/status](phase2_normal_same_level_sequences.md): earliest recorded Normal-start timestamp selected before label/boundary eligibility; freeze one usable normalized numeric level, never re-anchor an invalid/ambiguous first entry. Count eligible recorded IDs with each later same-level marker under strict entry<t<entry+W, W30/120/1440min; mature if entry+W<=UTC2018-10-03, entry>=2018-06-13. Completion-path share=completion-path IDs/eligible IDs, zero denominator NULL; no-completion complement is not failure/abandonment. Overlapping fail/end/retry/reset paths are not exclusive terminal outcomes. First fail/complete comparisons use their earliest later timestamps, not exhaustive subsequence search. Unmatched-outcome emissions use all retained valid same-ID/level history and no strictly prior start; different grain from paths. SQL27 numeric eligibility retained, name not required; neither content equality nor repeated starts validate attempts. All new metrics REQUIRES VALIDATION/cost-BLOCKED; attempt conversion/duration/exclusive outcome/recovery BLOCKED. Eight synthetic cases PASS; Dry Run1,130,801,168>1,073,741,824; no empirical values.
