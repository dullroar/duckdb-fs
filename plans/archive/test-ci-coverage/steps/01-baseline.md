---
id: 01-baseline
status: done
depends_on: []
touches:
  - "plans/test-ci-coverage/records/baseline.md"
lane: none
gate: "test -s plans/test-ci-coverage/records/baseline.md && python3 scripts/plan_preflight.py --all"
requirements: [R1]
evidence: "Exact main 8b31fa6: 57 native IDs and 80 subtests, one opt-in native skip. Cold and two warm Docker gates each passed 56 core and one real mount. GitHub exact main run 49005979161 passed required check, controls and docker. Profile found ~2.5 ms total Python CSV header parsing and ~0.4 s across 15 independent DuckDB connection/view setups."
---

# Measure the complete current gate

Record the tested commit, runner/OS, runtime versions, tool and lock pins, working directories, commands and exact check names. Include test node IDs or unittest IDs, parameter cases, subtests, skips and reasons. If a runner has no collection mode, record stable cases from its runner output. List the current hosted jobs and the exact branch rules using an authenticated read-only query. Distinguish hosted required jobs from local and manual jobs.

Run the applicable full suite and representative entry points three times on identical input. Record cold setup and warm measurements separately. For Actions, record queue, checkout, dependency setup, test and artifact/deploy stages separately. Read existing logs for deploy evidence. Leave live publish and deploy events to their regular authorized workflow.

Profile catalog setup and DuckDB fixture creation in `tests/conftest.py`, `tests/test_catalog.py` and `tests/test_catalog_edge_cases.py`. Load and validate fixture CSV metadata once per snapshot, then give each mutation test an isolated connection or copy. Compare pathname and read-only assertions in operations and path tests.

Trace callers and measure reads, parses, validation, hashing, setup and subprocess starts. List candidate duplicate assertions by covered invariant, input, observable effect, layer and execution environment. Record the unchanged baseline paths and any commands that could not run. Use this inventory to narrow step 02 and amend any missing paths before starting it.
