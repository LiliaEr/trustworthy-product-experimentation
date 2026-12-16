> Historical 2026-12-09 snapshot validation retained below. For the 2026-12-16 checkpoint see [current public summary](phase2_intermediate_publication.md). Earlier pass counts are historical, not this checkpoint's test totals.

# Phase 2 public validation summary

Prepared 2026-12-09 from the approved 95-path whitelist. This is a publication and transfer validation record, not a new analytical audit. Public base: `d7aa048131b016b8b051387718fbfa128355691b`; branch: `public/phase2-portfolio`.

## Current analytical status

| Scope | Status and limits |
| --- | --- |
| Inventory, data quality, activity, engagement and sessionization | Completed with documented measurement, sample, calendar, eligibility and instrumentation limitations; technical validation does not establish product semantics or representativeness. |
| Retention | Completed with documented limitations; observed cohort anchors are not verified installs, calendar maturity and activity definitions matter, and product interpretation remains Requires Validation. |
| Funnel definition and Step 2A | Completed. Step 2A registry historically recorded 191,866 PASS, 0 FAIL, 9 NOT VERIFIED, 4 NOT APPLICABLE (191,879 records). Private registry is unavailable. |
| Step 2B A-only execution | Completed historical authorized SELECT. Estimated/processed 948,401,168 bytes; billed 948,961,280 bytes; US, cache disabled, 1 GiB cap. Output 57,272,473 aggregate rows, 15,077,356,851 bytes, from 5,697,343 source events. Technical checks: 17,617 PASS / 0 FAIL; empirical gates: 2,462 PASS, 256 FAIL, 283 NOT APPLICABLE, 2 NOT VERIFIED. Empirical failures were not converted to technical passes. |
| Bounded storage trials | Completed for the declared bounded selections only. Canonical prototype: 491,368 original aggregate rows. Sharded trial: 1,968,235 original aggregate rows, 786,432 canonical pair facts, five logical groups; exact reconstruction recorded 0 schema/type/key/NULL/value/cardinality mismatches. An initial 512 MB allocator OOM and bounded recovery limitations remain documented. These do not establish full-scale feasibility. |
| Full exact canonical pipeline | **BLOCKED / NOT VERIFIED**. Source-version consistency, full-scale storage/recovery and required exact user scope remain unresolved. |
| Modules B/C/D | Not executed. Their historical dry-run estimates exceed the 1 GiB per-query cap. |
| Step 2C and attempt reconstruction | Not completed. Funnel/attempt conversion not calculated. |
| Flood-It Power BI | Not created. |
| Full public end-to-end reproducibility | Not established; restricted inputs and complete private validation records are intentionally absent. |

## Findings and preservation

The [cumulative report](../reports/phase2_product_analytics_report.md) retains all 59 findings F01–F59, their numerical results, denominators, dates, methodology, limitations and validation states. Publication checks compare numerical tokens in each finding with the research source; no analytical values are recomputed. Source citations to restricted evidence now point here and explicitly state unavailability. Historical checkpoint status is retained as history; the current status above governs. Actual screen identifiers, identifier extrema and singleton pair histories are not published or replaced with stable hashes. Synthetic boundary constants and fixture IDs in the unchanged code/tests are test data, not source identities.

## Restricted evidence

Six PRIVATE ONLY paths and eleven PRIVACY REVIEW REQUIRED paths are intentionally unavailable. The [public manifest](phase2_artifact_manifest.public.json) lists every path and availability status. References to these materials are historical evidence descriptions, not download links or claims that the evidence is publicly inspectable. This summary does not reconstruct private registries or individual identifiers. Private Parquet, checkpoints, temporary artifacts, credentials and external research artifacts were not transferred.

CSV05/07/12/13/14/20/21/24/25/27 are excluded pending privacy review. Their approved aggregate findings remain documented in public notes and the report; a summary does not provide equivalent raw validation coverage. Full CSV28A, execution receipts, lossless registries, prototype/trial manifests and trial review receipts remain private. All 20 published CSVs preserve their source bytes exactly; no research data were modified, rounded, suppressed or deleted.

## Sanitization and execution safeguards

Sixteen public copies were prepared from the approved source paths. Real historical job/request identifiers are removed, operational timestamp granularity is reduced to dates, actual temporary paths become logical artifact names, private links lead to this availability statement, and unnecessary local environment metadata is removed. Analytical byte counts, dates, measured trial results, methodology and limitations remain.

`src/floodit_bigquery.py` preserves the public source dataset in SQL and has no import-time query or credential lookup. Configure `FLOODIT_PROJECT_ID` before import or pass `create_client(project_id="YOUR_EXECUTION_PROJECT_ID")`; no personal execution-project default is supplied. Every real query still requires explicit authorization (`allow_execution=True`), a successful matching SELECT dry run and a positive maximum at most 1 GiB. Lower caller limits remain supported. Runtime job/request logging stays local; runtime-generated IDs are not historical publication evidence. Public examples and snippets do not authorize execution.

## Public test isolation and private validation

The completed validation identified five evidence-dependent cases. All five are now isolated without weakening their assertions or adding repository fixture/configuration files:

| Original case | Public remediation |
| --- | --- |
| `tests/test_phase2_board_screen_identity_validator.py::CSVValidatorTests::test_csv_registry_lossless_roundtrip_and_checksum` | Generates explicit synthetic aggregate/baseline/inventory CSV paths. Asserts actual SHA-256 provenance, unchanged input checksum, exact decoded registry round trip, required check fields and technical pass. |
| `tests/test_phase2_board_screen_identity_large.py::LargeValidatorTests::test_complete_contract_and_registry` | Uses the same explicit generated inputs. Preserves technical pass, checksum equality and exactly two empirical NOT VERIFIED states; fixture wrapper asserts actual provenance and registry equality. |
| `tests/test_phase2_board_screen_identity_large.py::LargeValidatorTests::test_pair_mass_change_rejected` | Uses generated input paths and preserves both technical failure and the exact mass/dependency FAIL assertion. |
| `tests/test_phase2_board_screen_identity_large.py::LargeValidatorTests::test_temporal_change_rejected` | Uses generated input paths and preserves both technical failure and the exact G13 temporal FAIL assertion. |
| Historical `ShardedTests::test_planned_closed_selection_under_cap` | Retained as `tests/test_phase2_board_screen_sharded.py::PrivateEvidenceTests::test_planned_closed_selection_under_cap`, asserting exactly 1,968,235 rows, fewer than 2,000,000 rows and exactly five groups against the private registry. Public synthetic tests independently cover selection arithmetic, multiple groups, exclusion of unrelated groups and missing/malformed evidence. |

The validators accept explicit `baseline_path` and `inventory_path` inputs. Those files supply both the validation data and their actual streamed SHA-256 provenance. They cannot be replaced by caller-supplied dummy hashes or dictionaries disconnected from file bytes. All three source files are rehashed before a registry is written; mutations fail. Default production paths still require the excluded real evidence. Missing provenance, schema, mass reconciliation, raw/normalized and temporal assertions remain fail-closed. No query or full-scale pipeline execution was added.

`selection_counts()` performs pure arithmetic over explicit evidence; `expected_selection()` separately loads the private lossless registry. The exact historical assertions are retained in an opt-in private group. With `FLOODIT_PRIVATE_VALIDATION` unset, one private test is explicitly SKIP and its historical validation remains NOT VERIFIED. Setting `FLOODIT_PRIVATE_VALIDATION=1` executes it: missing or invalid evidence fails, rather than skipping or passing. A separate negative verification actually requested this group and observed **1 FAIL / 0 PASS / 0 SKIP**, caused by the absent registry, confirming fail-closed behavior. This expected negative check is not included in the public suite's passing count.

### Complete public offline test result

**210 PASS; 0 FAIL; 1 SKIP; 0 deselected; 38 passing subtests.** One skipped historical private-evidence result is NOT VERIFIED, not an additional passing result. Existing analytical gates marked NOT VERIFIED (including source transfer and future D JOIN/user fields) remain unchanged even when their synthetic contract tests pass.

All public Python test files, including Phase 1, were selected without deselection. The run used existing local Python 3.14 dependencies, a synthetic `FLOODIT_PROJECT_ID=public-test-project`, disabled third-party pytest plugin autoload/bytecode/cache writes, an offline network guard and a repository write guard. Tests wrote only generated fixtures to temporary directories. Fresh dependency installation was not tested. No BigQuery client or ADC call reached the network. The dashboard package has an inherited test script referring to absent `tests/*.test.mjs`; there are no JavaScript test files to execute in this clone.

Public and explicit private commands are documented in the [README](../README.md#public-tests-and-private-evidence). Production entry points still require excluded evidence, immutable source/version proof remains absent, and full public analytical end-to-end reproducibility is not established.

## Targeted publication checks

- Reconciled the original 74 PUBLIC SAFE paths: 34 SQL, one requirements file, eight scripts, eleven tests and twenty CSVs. Initial transfer hashes matched all 74. Public test remediation now changes three scripts and three tests within those paths; the remaining 68 exact copies, including all 20 CSVs and all SQL, still match the research bytes. The manifest records current hashes and original research hashes for the six remediated paths.
- Reconciled sixteen sanitized copies and five publication paths. The two existing Phase 1 root files (README and ignore rules) were extended; three publication files are new. No other base file changed.
- All F01–F59 headings and finding numerical tokens match the source, excluding redacted execution identifiers and citation destinations. No analytical audit was rerun.
- All seventeen restricted paths are absent and explicitly ignored. No private Parquet, checkpoint, credential or external artifact was copied.
- Published relative Markdown file links resolve. Restricted evidence links resolve to this public availability summary.
- Complete public suite: **210 passed, 1 private test skipped, 0 failed, 0 deselected; 38 passing subtests**. The 22 mocked runner tests remain included. No BigQuery jobs, dry runs or network calls were made.
- Targeted fail-closed checks cover missing project configuration, rejection above 1 GiB, and no client query on cap rejection.
- Phase 1 baseline files remain byte-identical, except the approved README and ignore extensions. README analytical text is preserved; its formerly unrestricted test command now explicitly selects the three Phase 1 test files. All original ignore rules remain.
- Research HEAD, branch, tracked/untracked working-file hashes, status, Git index and local Git configuration match the pre-transfer snapshot. Public index, HEAD and branch remain unchanged.

The manifest records this public summary's SHA-256 and size. Only the manifest's own checksum is omitted to avoid self-reference. Other publication artifacts have current SHA-256 and size recorded. Nine approved paths changed during test isolation: three scripts, three tests, README, this summary and the manifest; no additional fixture or configuration paths were added. This record describes local publication checks, not independent verification of withheld evidence. No staging, commit, push, merge, history rewriting, BigQuery work or continuation of Step 2B was performed. Stop for review.
