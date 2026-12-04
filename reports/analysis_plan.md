# Reconstructed analysis and future-test decision plan

**Status: retrospective reconstruction, not preregistration.** Hypotheses, metric roles, thresholds and decisions below were written after inspecting the supplied data. Numerical thresholds are proposed teaching scenarios; they are not approved product requirements and cannot establish retrospective safety.

## Question and estimand

Does moving the first gate from level 30 to 40 improve D7 retention? The target estimand is the difference in player-level D7 retention, gate 40 minus gate 30, among all eligible randomized players. The available analysis includes all supplied rows by group label; without assignment logs it cannot establish a complete intention-to-treat population. Do not select players by rounds or observed gate exposure after assignment.

## Proposed future test

Randomize eligible new players 50/50 at player level; freeze eligibility, assignment and metric definitions before launch. D7 must have a documented calendar/time definition. Observe every player for the full D7 window and a fixed, identical rounds window before the final readout. Obtain a historical baseline independent of this experiment; 20% is an illustrative planning baseline here.

| Role | Metric | Proposed threshold and check |
|---|---|---|
| Primary | D7 retention difference | Two-sided alpha 0.05; 95% CI lower bound above zero, plus estimated gain at least 1 pp for the illustrative launch rule |
| Guardrail | D1 retention difference | Noninferiority margin: -0.5 pp; one-sided lower bound must exceed -0.5 pp |
| Guardrail | Mean rounds per player | Noninferiority margin: -5% relative to control; lower bound for relative effect must exceed -5% |

Guardrail margins express an assumed maximum acceptable loss: 500 D1 returns per 100,000 players and 5% of mean engagement. They need product approval and economic justification. A retention gain is not a revenue estimate: ARPU, conversion and gate-purchase data are absent. The primary 1 pp scenario corresponds to 1,000 additional D7 returns per 100,000 players. It is not derived from the observed effect.

For the proposed guardrail family, use conservative one-sided 97.5% lower bounds (Bonferroni across two checks). The rounds check needs a prespecified relative-effect interval and a credible tail model/sensitivity assessment. Existing absolute-effect percentile intervals do not implement this rule. If tail uncertainty prevents a reliable bound, safety is unresolved. A larger final sample may be needed to power guardrails; the table below only sizes the primary test.

MDE is the alternative used for power planning, not a guarantee of success. With a true effect exactly equal to a 1 pp launch threshold, an 80%-powered test against zero does not have 80% probability of satisfying the additional point-estimate threshold. Final planning must assess the joint launch rule and guardrail power.

## Validity and decision rules

1. Before reading outcomes, confirm planned split, reconcile all assignments with the export, check unique IDs and valid fields, and confirm complete observation windows. Investigate SRM below a prespecified diagnostic threshold (illustrative: 0.01); do not change the expected split to fit observed counts.
2. Stop the decision process for unresolved assignment, logging or observation problems. SRM alone is not proof of bias; low SRM p is an investigation trigger. This is a validity hold, not an outcome-based early stopping rule.
3. At one fixed final analysis, launch only after validity checks pass, the primary rule succeeds and both guardrails establish noninferiority. A CI crossing a guardrail margin is inconclusive, not proof of safety or harm. A failed launch rule means do not roll out; investigate, retain control or redesign as appropriate.
4. No repeated significance monitoring or sample extension based on interim p-values. Any safety monitoring requires a separate prespecified sequential plan.

## Sample-size scenarios

Normal approximation for two independent proportions, baseline D7 20%, positive alternative, equal groups, two-sided alpha 0.05 and 80% power. Rounded up per group. The approximation is

`n = ceil((z_(1-alpha/2) * sqrt(2*p_bar*(1-p_bar)) + z_power * sqrt(p0*(1-p0)+p1*(1-p1)))**2 / (p1-p0)**2)`,

where `p1 = p0 + MDE` and `p_bar = (p0+p1)/2`.

| Absolute MDE (pp) | Players per arm | Total players |
|---|---:|---:|
| 0.5 | 101,403 | 202,806 |
| 1 | 25,583 | 51,166 |
| 1.5 | 11,472 | 22,944 |

With R eligible assigned players per day, enrollment takes approximately ceil(total / R) days, followed by at least the full D7 window and reporting lag. R is unavailable, so no duration is claimed.

## Current exploratory analysis and multiplicity

D7 is the retrospectively selected primary endpoint; report its unadjusted two-sided p-value and marginal 95% CI. Separately, BH q-values across D1, D7 and rounds summarize an exploratory family of three comparisons. SRM is a separate validity diagnostic. BH does not correct retrospective endpoint selection or establish guardrail safety. Marginal CIs are not simultaneous intervals.

The supplied data show D7 -0.820 pp (95% percentile bootstrap CI -1.334 to -0.317 pp), permutation p about 0.00136 and exploratory BH q about 0.00408. D1 has not established the proposed -0.5 pp noninferiority margin. Relative rounds noninferiority has not been tested; tail sensitivity is substantial. The future launch rule is not applied retroactively as a confirmatory test.

**Current recommendation:** do not roll out gate 40 on this evidence. Retain gate 30 while checking assignment and follow-up. The observed negative D7 difference is not a validated causal estimate until these issues are resolved.
