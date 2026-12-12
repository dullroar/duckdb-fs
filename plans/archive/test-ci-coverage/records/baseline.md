---
gist: "Read me when: you compare the test and CI gate with its measured baseline."
---

# Baseline: duckdb-fs

## Identity, inputs and commands

Tested commit `8b31fa624920941fdca1b44408a053aa960d99d4`, clean isolated worktree, 2026-12-12. Linux x86-64 WSL2 kernel 6.6.87.2; Python 3.12.3. Lock: DuckDB 1.5.5, pytest 9.1.1, pyfuse3 3.5.0, trio 0.34.0. `Dockerfile` uses Ubuntu 24.04 and uv 0.11.7; `scripts/controls-requirements.txt` pins deterministic-controls to `3a2e9f3d95136958c54f73c831e84b971fc9a054`. All commands run at repository root. Native runs use an existing Python environment with those locked package versions, `PYTHONPATH="$PWD/src"`, `PYTHONDONTWRITEBYTECODE=1`, and scratch outside the repository; this is not a fresh dependency install.

Native collection: `python -m pytest --collect-only -q -p no:cacheprovider`. Full native suite, three independent processes, each with its own external `--basetemp`: `python -m pytest -q -p no:cacheprovider --basetemp "$SCRATCH/pytest-N" --durations=15`. The default integration skip applies. Three warm elapsed wall times: 6.21, 6.60, 6.68 s; each 56 passed, one skipped, 80 subtests passed. Initial native timings overlap a Docker build, so are not isolated causal measurements. Cold Python dependency installation was not measured. No source fixture is changed: mutation tests copy to `tmp_path`. A fresh timing comparison must avoid concurrent builds and use the same environment and input.

The fixture tree contains six summary and six details CSVs under `tests/fixtures/demo_weather_output`, plus plan preflight fixtures. Tests create malformed and changed files only under temporary directories. `tests/test_secret_guard.py` constructs neutral synthetic samples and temporary Git repositories. Subtests are included in the 80 count: their input cases live in the loops in `test_secret_guard.py` and `test_plan_preflight.py`; pytest collection does not enumerate them separately.

## Collected node IDs

Each heading gives the test file. Join the path and each slash-separated name or class with `::` to reconstruct the exact node ID. Bracketed suffixes are distinct parameter cases. The collection reports 57 tests.

### `tests/test_catalog.py`

- `test_demo_weather_corpus_and_facets`
- `test_predicate_order_is_equivalent`
- `test_details_keep_only_reliable_facets`
- `test_source_file_is_visible_when_any_row_matches`
- `test_unknown_or_nonmatching_predicates_fail`
- `test_catalog_rejects_bad_header_and_duplicate_basenames`
- `test_zero_byte_details_are_ignored`
- `test_input_fingerprint_requires_remount`

### `tests/test_catalog_edge_cases.py`

- `test_run_date_normalization_and_error_status`

### `tests/test_fuse_integration.py`

- `test_real_mount_exposes_gx_fixture`

### `tests/test_fuse_operations.py`

- `test_root_query_directories_and_source_file`
- `test_direct_lookup_does_not_enumerate_parent`
- `test_open_directory_holds_and_releases_snapshot`
- `test_mutations_report_erofs[mkdir]`
- `test_mutations_report_erofs[unlink]`
- `test_mutations_report_erofs[rmdir]`
- `test_changed_input_returns_eio`

### `tests/test_paths.py`

- `test_component_round_trip_handles_filesystem_significant_values`
- `test_invalid_components_fail[noequals]`
- `test_invalid_components_fail[a=b=c]`
- `test_invalid_components_fail[=value]`
- `test_invalid_components_fail[facet=]`
- `test_invalid_components_fail[a=%ZZ]`
- `test_canonicalization_is_order_independent_and_rejects_reuse`

### `tests/test_plan_preflight.py`

- `PreflightCliTests / test_all_checks_only_active_folders_with_steps`
- `PreflightCliTests / test_bad_input_exits_two`
- `PreflightCliTests / test_clean_and_done_fixtures_pass`
- `PreflightCliTests / test_lane_fails_with_gate_of_independent_step`
- `PreflightCliTests / test_note_is_counted_but_visible_only_on_request`
- `PreflightCliTests / test_overlap_fails_with_gate_of_one_member`
- `GraphTests / test_ancestor_of_only_one_member_cannot_witness_a_conflict`
- `GraphTests / test_block_inline_and_quoted_values_parse_the_same`
- `GraphTests / test_dependency_cycle_gets_a_diagnostic`
- `GraphTests / test_done_or_unknown_dependencies_do_not_connect_live_steps`
- `GraphTests / test_segment_overlap`
- `GraphTests / test_transitively_ordered_pairs_are_ignored`

### `tests/test_secret_guard.py`

- `TestRules / test_each_rule`
- `TestRules / test_generic_formats`
- `TestRules / test_generic_needs_length_and_entropy`
- `TestRules / test_placeholders`
- `TestRules / test_private_key_kinds`
- `TestExceptions / test_allow_entry_needs_reason`
- `TestExceptions / test_fingerprint_allow`
- `TestExceptions / test_inline_allow_needs_reason`
- `TestFiles / test_binary_file`
- `TestFiles / test_forbidden_names`
- `TestFiles / test_large_file`
- `TestFiles / test_npmrc_with_token`
- `TestFiles / test_unreadable_file`
- `TestModes / test_bad_range_and_not_a_repo`
- `TestModes / test_history`
- `TestModes / test_new_ref`
- `TestModes / test_range_added_and_removed`
- `TestModes / test_range_forbidden_file_and_spaces`
- `TestModes / test_staged`
- `TestModes / test_tracked`
- `TestRedaction / test_secret_never_printed`

The only default skip is `tests/test_fuse_integration.py::test_real_mount_exposes_gx_fixture`: `set DUCKDB_FS_RUN_FUSE_TESTS=1 to perform a real FUSE mount`. The Docker gate instead selects this case and rejects any skipped mount.

## Workflow and hosted baseline

`.github/workflows/context.yml` is the only workflow: pull requests and pushes to main; contents read permission; `controls`, `check`, `docker` on ubuntu-latest. Both `controls` and `check` run `python3 scripts/secret_guard.py --tracked` and, for pull requests, `python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"`; both run `python3 scripts/check_context.py`. `check` also runs `python3 scripts/plan_preflight.py --all`. `docker` checks the FUSE device and runs `bash scripts/test_docker.sh`. The Docker script builds indexed worktree paths, runs controls and `uv run --offline --locked pytest -m 'not integration'` as normal user without network, then runs `DUCKDB_FS_RUN_FUSE_TESTS=1 ... pytest -m integration` without network, with `/dev/fuse`, SYS_ADMIN and conditional AppArmor override. It checks JUnit for the mount case and rejects skips. No artifact or deployment step exists in this workflow; no live publish or deploy was invoked.

Authenticated read-only main branch and rules queries returned main at the tested commit. Legacy protection reports no required contexts, but repository ruleset 27270366 requires strict up-to-date `check`, `controls`, `docker`, a pull request, and blocks deletion and non-fast-forward updates. Its pull request rule requires zero approvals, dismisses stale reviews, requires extra approval for unattributed changes, and permits merge, squash and rebase. These three jobs are hosted required checks; native pytest and manual Docker are local evidence, not named hosted requirements.

[Hosted push run 49005979161](https://github.com/dullroar/duckdb-fs/actions/runs/49005979161) is on the exact tested commit; all three required jobs succeeded. Created 17:48:04 UTC, jobs started 17:48:07, so queue was about 3 s. Checkout about 1 s each. `controls` finished 17:48:15, `check` 17:48:17, `docker` 17:49:40. Push correctly skipped both PR-only range scans. Docker build/test step was about 89 s; its logged apt setup 22.2 s, locked uv sync 21.0 s, controls-cache setup 6.2 s, image export 17.8 s; core 56 passed, one deselected in 9.09 s; mount one passed, 56 deselected in 0.65 s. These overlapping build stages do not sum to the job wall time. There is no artifact/deploy stage in this workflow. This exact-main result is not evidence for a later candidate.

## Profile and assertion ownership

Instrumented focused pytest run over catalog, edge cases and operations: 16 passed in 1.01 s. Wrappers counted 166 Python CSV header reads/parses, 534 size/mtime stat fingerprints, 15 DuckDB connections and 15 view creation/validation calls. Aggregate instrumented elapsed: header 0.0025 s, fingerprint 0.0019 s, connections 0.0848 s, view creation and result-type validation 0.3179 s. One observed subprocess start is pytest/environment overhead; these focused application tests launch no subprocess. Timing overlaps Docker work and is diagnostic only. Python header counts do not measure DuckDB internal CSV parsing: `read_csv` views are lazy and queries can reread inputs. There is no content hashing in the catalog; fingerprints use size and mtime, while secret guard independently hashes exception fingerprints. Full suite timing shows secret guard subprocess-based cases dominate: first run's forbidden names 0.92 s and rule cases 0.70 s. Do not infer a large end-to-end saving from header parse counts.

`catalog` is function-scoped: five query tests construct separate catalogs for the same immutable fixture. Operations constructs seven more catalogs, including the three distinct mutation method parameters and one catalog on an isolated copy for input change; malformed header, duplicate name, empty details, changed input and generated date/error input construct their own inputs. `GXCatalog.from_input_root` discovers files, fingerprints, parses headers and checks required columns and duplicate names, then creates a private DuckDB connection and views and validates result types. `GXQuery` invokes catalog checks and queries; `assert_unchanged` fingerprints before reads. Reuse must preserve snapshot change detection, independent connections or isolated copies for mutations, and tests that deliberately validate distinct inputs. Never mutate the committed source fixture or reuse a stale snapshot after changing source files.

Candidate overlaps, not approved removals:

| Invariant and input | Owners and observable layer | Decision |
| --- | --- | --- |
| FAIL/CUSTOMERS source visible and content | `test_source_file_is_visible_when_any_row_matches` checks full bytes and source match at query/catalog layer; `test_root_query_directories_and_source_file` checks first 64 bytes through FUSE operations; real mount checks full bytes via kernel mount | Keep all three: different callers and runtime environments. |
| Predicate order | `test_predicate_order_is_equivalent` checks query listing; `test_canonicalization_is_order_independent_and_rejects_reuse` checks path canonicalization | Keep both layers. |
| Changed file | `test_input_fingerprint_requires_remount` checks catalog exception; `test_changed_input_returns_eio` checks FUSE translation to EIO | Keep both. |
| Read-only methods | `test_mutations_report_erofs` has mkdir, unlink and rmdir cases | Keep each operation; same errno does not establish equivalent dispatch. |
| Invalid path | five parameter cases cover distinct malformed components | Keep all. |

Most promising narrow experiment: reuse validated metadata for the unchanged fixture per worker while constructing an independent connection for each test. It requires an explicit freshness boundary and tests for one parse per snapshot, invalidation and isolation. Current `steps/02-reuse.md` must permit every changed implementation and test path before work starts. The profile also suggests connection/view work, rather than Python header reading, is the measurable cost; if isolation forces that cost to remain and repeat measurements show no worthwhile improvement, record a no-change decision rather than weaken checks. Full ownership mapping is required before any assertion retirement.

## Local Docker measurements

`bash scripts/test_docker.sh` ran three times on the tested worktree with the existing Docker engine and FUSE device. Cold image build and gate: 64.017 s wall; subsequent warm builds and gates: 12.642 and 11.639 s wall. All three passed: 56 core tests passed and one deselected; one real mount passed and 56 deselected, with no mount skips. Core and mount containers had network disabled. These are whole-gate elapsed times, including build and teardown; the cold build is not comparable to the warm runs. The host's first native measurements overlapped the cold Docker build. Raw logs and exact command output remain outside Git.
