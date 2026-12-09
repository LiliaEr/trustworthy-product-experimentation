# Phase 2 Event Taxonomy

## Current public status (2026-12-09)

Inventory, data quality, activity, engagement, sessionization and retention analyses are completed with documented limitations. Funnel definition and Step 2A are completed. Step 2B A-only execution and bounded storage trials are completed. The full exact canonical pipeline is **BLOCKED / NOT VERIFIED**. Modules B/C/D were not executed. Step 2C and attempt reconstruction are not completed; funnel/attempt conversion was not calculated. Flood-It Power BI was not created. Full public end-to-end reproducibility is not established.

> Public edition: historical checkpoints below retain their original dates, results, denominators, limitations and validation states; the current status above governs. Restricted source tables, private registries, execution receipts and bounded-trial artifacts are unavailable in this repository. Evidence availability and offline reproduction limits are recorded in [the public validation summary](phase2_public_validation_summary.md). Embedded historical validation snippets may require excluded evidence and are not a public end-to-end reproduction recipe. Actual identifiers, identifier extrema and individual pair histories are not published.


Prepared 2026-12-06 from retained aggregate results 01–14 and `phase2_progress.md` only. No new queries or metric calculations were performed for this documentation. Source: `firebase-public-project.analytics_153293282.events_*`, 2018-06-12–2018-10-03.

This is an obfuscated demonstration sample. Every daily table contains exactly 50,000 rows; the selection mechanism is unknown. Completeness, randomness and representativeness are not established. Results describe recorded rows and pseudonymous identifiers, not the full application or known people. The source limitation was verified in the prior audit against [Google's dataset documentation](https://developers.google.com/analytics/bigquery/app-gaming-demo-dataset); this phase made no external requests.

## Interpretation and observed evidence

Categories and purposes below are provisional hypotheses from names plus observed parameter availability; no event-contract semantics have been verified. Counts, distinct pseudonymous identifiers and active days are retained audit observations, not newly computed metrics. Identifiers overlap across events and must not be summed. Main parameters omit repetitive Firebase context when more specific keys exist; exact event/key coverage is in the [dictionary](phase2_data_dictionary.md).

Evidence: [SQL 05](../sql/phase2/05_event_inventory.sql) / [CSV 05 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence) and [SQL 13](../sql/phase2/13_event_parameter_coverage.sql) / [CSV 13 — unavailable; public summary](phase2_public_validation_summary.md#restricted-evidence).

## Acquisition

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `firebase_campaign` | Campaign attribution emission candidate | 5411 | 2735 | 114 | `campaign`, `click_timestamp`, `content`, `gclid`, `medium`, `source`, `term` | Acquisition context, not proof of install or causal acquisition. |
| `first_open` | First-open emission candidate | 4322 | 4319 | 109 | `previous_first_open_count`, `system_app`, `system_app_update`, `update_with_analytics` | One cohort-anchor candidate; repeats and earlier activity exist. |
| `dynamic_link_app_open` | Link-associated app open candidate | 19 | 11 | 10 | `campaign`, `dynamic_link_accept_time`, `dynamic_link_link_id`, `dynamic_link_link_name`, `medium`, `source` | Re-engagement/acquisition context; not necessarily a new user. |
| `dynamic_link_first_open` | Link-associated first open candidate | 16 | 16 | 16 | `campaign`, `dynamic_link_accept_time`, `dynamic_link_link_id`, `dynamic_link_link_name`, `medium`, `source` | Acquisition context; do not substitute for first_open without validation. |
## Sessions

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `session_start` | Recorded session-start emission | 74353 | 12261 | 114 | `firebase_conversion`, `firebase_event_origin`, `firebase_screen`, `firebase_screen_class`, `firebase_screen_id` | Count raw starts; no ID or one-to-one session guarantee. |
## Engagement

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `screen_view` | Screen observation candidate | 2247623 | 14077 | 114 | `firebase_event_origin`, `firebase_previous_class`, `firebase_previous_id`, `firebase_previous_screen`, `firebase_screen`, `firebase_screen_class`, `firebase_screen_id` | Screen navigation diagnostic; not baseline Engagement DAU alone. |
| `user_engagement` | Engagement-time emission candidate | 1358958 | 13588 | 114 | `engagement_time_msec` | Sensitivity activity proxy only when recorded engagement time is positive; automatic emission possible. |
| `select_content` | Content selection candidate | 105139 | 11111 | 114 | `content_type`, `item_id` | Proposed explicit engagement action after value/instrumentation checks. |
| `challenge_a_friend` | Challenge invitation candidate | 524 | 246 | 109 | `board` | Proposed social action; board identity unvalidated. |
| `challenge_accepted` | Challenge acceptance candidate | 5 | 4 | 5 | `board` | Proposed social action; only 5 recorded rows. |
## Gameplay

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `level_start_quickplay` | Quickplay level start candidate | 523430 | 10166 | 114 | `board` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_end_quickplay` | Quickplay level end candidate | 349729 | 8168 | 114 | `board` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `post_score` | Score posting candidate | 242051 | 8580 | 114 | `level`, `level_name`, `score`, `time` | Gameplay activity; not a proven unique attempt result or duration. |
| `level_fail_quickplay` | Quickplay level fail candidate | 137035 | 6343 | 114 | `board` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_reset_quickplay` | Quickplay level reset candidate | 122278 | 3517 | 114 | `board` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_start` | standard gameplay level start candidate | 74417 | 4774 | 114 | `level`, `level_name` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_end` | standard gameplay level end candidate | 54582 | 4378 | 114 | `level`, `level_name` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_retry` | standard gameplay level retry candidate | 43345 | 3528 | 114 | `level`, `level_name` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_retry_quickplay` | Quickplay level retry candidate | 29939 | 2940 | 114 | `board` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_fail` | standard gameplay level fail candidate | 17353 | 2379 | 114 | `level`, `level_name` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `use_extra_steps` | Extra-step use candidate | 8945 | 1884 | 114 | `item_name`, `value`, `virtual_currency_name` | Gameplay action and virtual-economy diagnostic; no cash inference. |
| `level_reset` | standard gameplay level reset candidate | 8535 | 1806 | 114 | `level`, `level_name` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `no_more_extra_steps` | Extra-step exhaustion/notification candidate | 2792 | 1193 | 114 | `value` | Gameplay-context diagnostic; not baseline positive-action evidence until semantics checked. |
## Progression

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `level_complete_quickplay` | Quickplay level complete candidate | 191088 | 5676 | 114 | `board`, `value` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `level_up` | Level advancement candidate | 35666 | 3898 | 114 | `level`, `level_name`, `value` | Progression diagnostic; not necessarily a distinct completed attempt. |
| `level_complete` | standard gameplay level complete candidate | 33986 | 3658 | 114 | `level`, `level_name`, `value` | Observed gameplay/progression record; attempt identity and ordering need validation; end/fail/complete are not interchangeable. |
| `completed_5_levels` | Five-level milestone candidate | 1867 | 1597 | 114 | `level`, `level_name`, `value` | Milestone diagnostic; do not add to level_complete counts. |
## Monetization

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `spend_virtual_currency` | Virtual-currency spend candidate | 9363 | 2044 | 111 | `item_name`, `value`, `virtual_currency_name` | Economy diagnostic; not monetary revenue, excluded from baseline engagement allowlist. |
| `ad_reward` | Ad-reward emission candidate | 1912 | 354 | 114 | `ad_event_id`, `ad_unit_code`, `type`, `value` | Reward diagnostic; not validated ad view, session or revenue. |
| `in_app_purchase` | Purchase-record emission candidate | 27 | 27 | 23 | `currency`, `price`, `product_id`, `product_name`, `quantity`, `validated`, `value` | Purchase-event presence; monetary metrics blocked pending units/validation. |
## Technical/System

| Event | Assumed purpose | Records | Identifiers | Active days | Main observed parameters | Possible use / restriction |
|---|---|---:|---:|---:|---|---|
| `app_exception` | Application exception candidate | 5156 | 789 | 114 | `fatal`, `timestamp` | Technical diagnostic; fatal flag semantics unverified. |
| `os_update` | OS update emission candidate | 3290 | 3003 | 114 | `previous_os_version` | Environment diagnostic; no active-use inference. |
| `app_remove` | App removal emission candidate | 2639 | 2635 | 114 | `firebase_event_origin` | Lifecycle diagnostic; not direct evidence of a current active user. |
| `app_update` | App update emission candidate | 2473 | 2312 | 114 | `previous_app_version` | Lifecycle diagnostic; no foreground action assumption. |
| `error` | Error emission candidate | 1714 | 595 | 110 | `error_value` | Technical diagnostic; codes/causes uninspected. |
| `app_clear_data` | Data-clear emission candidate | 17 | 15 | 17 | `firebase_event_origin` | Identity/lifecycle risk diagnostic; no direct user-activity inference. |
| `notification_foreground` | Foreground-notification emission candidate | 1 | 1 | 1 | `message_device_time`, `message_id`, `message_name`, `message_time` | Notification diagnostic; the name alone does not establish user interaction. |
## Unknown

No event is assigned here in this provisional mapping. This does not imply all meanings are verified; ambiguous events can be reassigned after instrumentation review.

## Candidate active-user definitions

These are proposed contracts for implementation, not calculated metrics or confirmed behavioral definitions.

**Observed activity O:** any recorded event, including technical/background records. This is deliberately labelled Observed DAU/WAU/MAU, not engagement.

**Gameplay set G (baseline candidate):**

`level_start`, `level_start_quickplay`, `level_end`, `level_end_quickplay`, `level_complete`, `level_complete_quickplay`, `level_fail`, `level_fail_quickplay`, `level_retry`, `level_retry_quickplay`, `level_reset`, `level_reset_quickplay`, `post_score`, `use_extra_steps`, `level_up`, `completed_5_levels`.

**Engagement set E (baseline candidate):** G plus `select_content`, `challenge_a_friend`, `challenge_accepted`. G includes progression-result observations as evidence of gameplay, not additional attempts. The semantic allowlist still Requires Validation.

**Sensitivity-only alternatives:** add screen_view; separately add user_engagement only when the unique engagement_time_msec slot is finite and >0. Both can be generated automatically, so neither qualifies on its name alone. Publish definitions separately, never silently change E to improve counts. no_more_extra_steps is excluded from G/E until its action-versus-notification semantics are checked.

Acquisition emissions, session_start alone, purchase/reward/spend records alone, Technical/System and Unknown are excluded from baseline E/G. Some may occur during real interaction, but that is not sufficient evidence to classify a technical or background-only identifier-day as engaged. The allowlist is more conservative than the category label.

Use the same eligibility, calendar and event set in a metric's numerator/denominator. Identity remains user_pseudo_id, not a person. See [metric definitions](phase2_metric_definitions.md) for NULL, boundaries and statuses.
