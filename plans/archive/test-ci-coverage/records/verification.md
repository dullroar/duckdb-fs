---
gist: "Read me when: you compare the full test gate and coverage with the baseline."
---

# Verification record

## Scope and result

The baseline is `8b31fa624920941fdca1b44408a053aa960d99d4`. The fixed candidate reviewed and measured is `28cfae9925e60be8815c04ca7c8b152a7656853a`. The subsequent working head is `ebb886cd120794750652430736bf5f1ab76453ec`: its changes from the measured snapshot are the review decision record and step 03 status/evidence only. This verification record is a further uncommitted change. Neither the measurements nor the review establish hosted success for the final candidate.

The diff from baseline to current head changes agent guidance, README acknowledgment, matching review skills, generated memory index, maintenance guidance and plan records/status. Production code, tests, fixture data, dependency pins, Dockerfile, scripts and workflow files are unchanged. No assertion was removed; the [assertion map](assertions.md) identifies the retained owners and gates. Therefore a mutation of a replacement assertion for removed work has no target. A separate scratch probe of retained freshness behavior is described below. No coverage percentage was measured.

The only workflow is `context`: pull requests and pushes to main, with `controls`, `check` and `docker` jobs. Its events, checkout pin, permissions, conditions, jobs, commands and FUSE configuration are unchanged. There are no tag, dispatch, schedule, artifact, deployment or release steps in that workflow to compare. The authenticated baseline rules require `controls`, `check` and `docker` with strict status checks; see [baseline](baseline.md). Exact final-candidate hosted results are pending. A successful earlier push is not a substitute for the latest required job attempts and checkout identity. The PR-only range scans must be checked on a PR; their expected push skips are not PR evidence.

A fresh read-only review of the fixed measured candidate found no material issues; see [review](review.md). It did not run tests or Docker and does not review later record-only changes. The measured no-change decision retains per-catalog snapshots, independent connections and each layer's assertions; it does not claim one parse across the suite.

## Paired measurements

On the same Linux WSL2 host and installed Python environment in [baseline](baseline.md), two separate Git-rooted checkouts of the baseline and measured candidate were used. The runner primed each Docker cache separately and compared collection output with `cmp`; all 57 collected IDs matched exactly. Three warm pairs followed, with candidate first in pair 2 and baseline first in pairs 1 and 3. Docker and native runs were separate, not concurrent. Raw logs remain outside Git.

For Docker each checkout ran `bash scripts/test_docker.sh`; for native each ran `PYTHONPATH="$PWD/src" PYTHONDONTWRITEBYTECODE=1 python -m pytest -q -p no:cacheprovider --basetemp "$SCRATCH/pair-N-VARIANT-native"` with the existing locked-version environment. The Docker script builds the indexed snapshot, runs controls and all core tests without network, then executes the real mount gate without network. These are warm whole-gate wall times in seconds, including build and cleanup:

| Run | Baseline Docker | Candidate Docker | Baseline native | Candidate native |
| --- | ---: | ---: | ---: | ---: |
| 1 | 11.128 | 11.141 | 5.853 | 5.787 |
| 2 | 10.996 | 10.844 | 5.995 | 5.918 |
| 3 | 12.019 | 11.596 | 5.857 | 5.958 |
| Median | 11.128 | 11.141 | 5.857 | 5.918 |
| Range | 10.996–12.019 | 10.844–11.596 | 5.853–5.995 | 5.787–5.958 |

Every Docker run passed 56 core tests with one integration case deselected, then passed the one real mount case with 56 deselected and no mount skip. Every native run reported 56 passed, one expected integration skip and 80 subtests passed. The native skip says to set `DUCKDB_FS_RUN_FUSE_TESTS=1`; it is not mount evidence. Three pairs are too few to estimate a stable performance distribution; medians and ranges are descriptive only and show no established savings. Cold setup is separately recorded in the baseline. Do not extrapolate these host results to Actions or Windows.

## Retained assertion sensitivity

On the measured candidate, the catalog remount and FUSE EIO tests both passed unchanged. In a separate scratch process, a temporary pytest plugin replaced `GXCatalog.assert_unchanged` in memory with a no-op. Both tests then failed for the intended missing `InputChangedError` and `FUSEError`, respectively. The probe made no tracked changes. It demonstrates sensitivity to this specific regression, not all possible defects.

## Outstanding evidence

- The step 04 evidence marker records the result of `python3 scripts/plan_preflight.py --all`, `git diff --check` and the full local Docker gate for the record-bearing candidate.
- The latest hosted `controls`, `check` and `docker` results for the exact final PR candidate, including checkout SHA and PR-only range checks, remain pending. Missing, stale, skipped, neutral or failed jobs are not successful evidence.
- No release or deployment was triggered.

## Hosted implementation candidate

[PR #11](https://github.com/dullroar/duckdb-fs/pull/11) had base `8b31fa624920941fdca1b44408a053aa960d99d4`, implementation head `ebb886cd120794750652430736bf5f1ab76453ec` and synthetic candidate `739a288edac3e88c32f8ef6ba100eb9ee1428365`. The candidate had the recorded base and head parents and its tree matched the head tree.

- `.github/workflows/context.yml` attempt 1 completed with `controls` (success), `docker` (success), `check` (success). [Actions run](https://github.com/dullroar/duckdb-fs/actions/runs/49019192984)

The archive update requires an independent exact-head run before merge. The PR keeps that final hosted result and merge record.

The checkout logs for all three jobs matched synthetic candidate `739a288edac3e88c32f8ef6ba100eb9ee1428365`. The PR-only secret-range step ran and succeeded in both `check` and `controls`. The `docker` job ran the core and real mount gates.
