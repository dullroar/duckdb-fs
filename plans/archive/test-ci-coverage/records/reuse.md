---
gist: "Read me when: you review the catalog fixture reuse decision and its measurements."
---

# Fixture reuse decision

At step 01 commit `99f2f644ac5976e4526039faad4ff34f424444c5`, keep the existing function-scoped catalogs, production constructor, tests and gate. No assertions or setup are retired. The approved goal permits a measured no-change decision when savings are not worthwhile. The plan owner accepts that decision for reuse across independent catalogs: each constructor validates its own private snapshot, and files are parsed again across the suite. The experiment does not justify adding a cache and its safety machinery. R2 isolation and assertion ownership remain in force.

## Experiment

On the same Linux/Python environment described in [baseline](baseline.md), run the three files `tests/test_catalog.py`, `tests/test_catalog_edge_cases.py`, `tests/test_fuse_operations.py` in independent pytest processes with the exact locked environment, external basetemp, bytecode and pytest cache disabled. No concurrent Docker build ran. The scratch-only pytest plugin replaced `_header` with a process-local `functools.lru_cache` keyed by path and returned immutable sets. The original constructor, stat checks, DuckDB connection per catalog, views, result-type validation, tests and inputs remained in place. This is deliberately an upper-bound experiment, not a safe proposed cache: it does not check file changes, replacements or removal. It is not shipped.

Six baseline and six experiment runs all passed 16 cases. Measured external wall seconds:

| Order | Baseline | Experiment |
| --- | --- | --- |
| baseline first, pairs 1–3 | 1.06, 1.11, 1.11 | 1.02, 1.03, 1.04 |
| experiment first, pairs 4–6 | 1.03, 1.03, 1.02 | 1.05, 1.03, 1.03 |

The first order suggested a gain which disappeared with reversed order; these process timings do not establish a speedup. Each experiment counted 120 hits and 46 misses out of 166 header calls; instrumented header miss time was 0.64–0.69 ms in the six runs. The earlier baseline counted 166 header calls in about 2.5 ms and included concurrent work, so it is an approximate bound, not a precise savings claim. The instrument does not count DuckDB's internal CSV reads. The prior profile measured 15 independent connections plus view construction and validation at about 0.40 s in aggregate, but sharing connections would change isolation and is not justified.

Scratch probes confirmed that this path-only cache returns stale metadata after a header rewrite and after deletion. Two independent catalogs isolated a temporary DuckDB table. A safe longer-lived cache would need tests and machinery for replacement, changed contents, validation rules, missing files and tampering, plus per-test mutable state; current size/mtime fingerprint alone is not a content hash. Retain constructor calls for malformed headers, duplicate basenames, invalid values and other validation paths. Mutation tests must continue to copy input to temporary paths. A global shared connection or production cache is not an acceptable substitute.

No removed work means the prescribed fixed mutation of retained assertions has no target; no coverage reduction is claimed. The ownership map and distinct boundaries are in [assertions](assertions.md). Windows was not measured: the real mount and Docker FUSE gate require a Linux Docker host and FUSE; no Windows support claim follows. Raw timing and scratch experiment files are outside Git. No live publish was run.

The unchanged full native suite was rerun after the experiment: 5.89 s wall, 56 passed, one expected mount skip and 80 subtests passed. This single warm measurement is not comparable as a causal before/after result to the overlapping baseline runs. The original Docker/FUSE paths are unchanged; the three full baseline Docker gates are recorded in [baseline](baseline.md). A fresh whole-Docker run on this documentation candidate remains to be recorded separately.
