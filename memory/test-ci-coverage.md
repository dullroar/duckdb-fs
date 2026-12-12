---
gist: "Read me when: you change test fixtures, assertions or the full verification gate."
---

# Test and gate maintenance

For shared input metadata, read and validate once per relevant immutable snapshot or isolated worker when measurement supports reuse. Keep each test's mutable files, database connections and environment independent. Copy source fixtures before mutation. A cache must detect replacement, content and validation changes, missing files and tampering. Tests must prove refresh and isolation. Do not bypass constructor validation for malformed inputs. The measured decision for this repository keeps separate catalog snapshots; see the [reuse record](../plans/archive/test-ci-coverage/records/reuse.md).

Before adding an assertion, find its existing owner and check the input, positive and negative cases, observable effect, layer and execution environment. If you retire one, map it to retained assertions and update links from every requirement, check and caller that it covers. Do not remove different boundaries merely because visible results overlap. See the [assertion map](../plans/archive/test-ci-coverage/records/assertions.md).

From the repository root, `bash scripts/test_docker.sh` builds the indexed worktree and runs the full applicable core and real FUSE mount gates. Stage intended new or deleted paths before the build. The core runs without network as a normal user; the separate mount gate requires Linux Docker, `/dev/fuse` and the privileges described in the [README](../README.md). A skipped mount fails the script. `uv run --locked pytest` runs the native suite; its default FUSE skip is not mount evidence. Use `DUCKDB_FS_RUN_FUSE_TESTS=1 uv run --locked pytest -m integration` only on a working FUSE host. Report every skip with its reason.

Record the exact Git base and candidate head, working-tree and index state, commands and outcomes. A local result does not prove hosted checks. For the exact hosted candidate and latest attempts, verify successful `controls`, `check` and `docker` jobs. Distinguish missing, stale, skipped, neutral or failed jobs from success. The PR-only secret range scan is expected to skip on a push; that does not establish its PR result. Do not claim full gate success if the mount or required job evidence is absent.

Use the repository's matching read-only review skills for a fixed snapshot. Give the reviewer the rules, plan, patch and evidence without publication credentials. Record scope, findings, repairs, unresolved items and skipped checks. Recheck the exact repaired candidate.
