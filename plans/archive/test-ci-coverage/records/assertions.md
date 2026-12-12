---
gist: "Read me when: you assess assertion ownership and the fixture reuse decision."
---

# Assertion ownership

No test, assertion or prerequisite is removed. Baseline inventory and full node IDs are in [baseline](baseline.md). Names below are the test function names in the indicated files; the bracketed operation or component denotes its pytest parameter. All rows satisfy R2's preservation of the existing gate and R4's coverage comparison; the exact baseline is R1. Both the native full suite and Docker core consume all non-integration rows; the hosted `docker` job runs that core and the real mount separately. The full native default suite collects the mount but skips it unless explicitly enabled. Hosted `controls` and `check` run context and secret checks rather than these application assertions. The comparisons below are candidate duplicate groups, not proposed deletions.

| Old test and assertion | Invariant, fixture and boundary | Retained test and consuming gate | Verification evidence |
| --- | --- | --- | --- |
| `test_catalog.py` / `test_source_file_is_visible_when_any_row_matches`: selected source name, full bytes and source match | FAIL/CUSTOMERS/LAST_NAME query on committed demo corpus; query and catalog | Same test; native and Docker core | 16 focused cases pass in all 12 experiment processes; baseline full and Docker pass. |
| `test_fuse_operations.py` / `test_root_query_directories_and_source_file`: directory traversal and first 64 bytes | Same corpus and FAIL/CUSTOMERS, operations API | Same test; native and Docker core | Same focused passes; source query assertion does not exercise operations. |
| `test_fuse_integration.py` / `test_real_mount_exposes_gx_fixture`: full file bytes through mounted path | Same corpus; actual kernel FUSE mount | Same test; Docker mount and explicitly enabled integration | Three baseline Docker runs passed real mount with zero skips; default native skip is recorded. |
| `test_catalog.py` / `test_predicate_order_is_equivalent`: both listings equal | Same corpus, query output | Same test; native and Docker core | Focused passes; output equality is beyond tuple ordering. |
| `test_paths.py` / `test_canonicalization_is_order_independent_and_rejects_reuse`: canonical order and duplicate rejection | Path normalization, pure function; positive and negative | Same test; native and Docker core | Baseline full and Docker passes; different boundary from listing. |
| `test_catalog.py` / `test_input_fingerprint_requires_remount`: exception after copied file changes | Temporary corpus, catalog freshness | Same test; native and Docker core | Focused passes. |
| `test_fuse_operations.py` / `test_changed_input_returns_eio`: EIO after copied file changes | Temporary corpus, FUSE error translation | Same test; native and Docker core | Focused passes; catalog exception alone cannot prove translation. |
| `test_fuse_operations.py` / `test_mutations_report_erofs` for mkdir, unlink, rmdir | Each operation rejects mutation with EROFS | Same three parameters; native and Docker core | Focused passes; each operation has separate dispatch. |
| `test_paths.py` / `test_invalid_components_fail` for noequals, a=b=c, =value, facet=, a=%ZZ | Distinct malformed path components raise PathError | Same five parameters; native and Docker core | Baseline full and Docker passes. |
| `test_catalog.py` / `test_catalog_rejects_bad_header_and_duplicate_basenames`, `test_zero_byte_details_are_ignored`; `test_catalog_edge_cases.py` / `test_run_date_normalization_and_error_status` | Invalid and valid distinct generated or copied corpora, constructor validation and query results | Same tests; native and Docker core | Focused passes. Do not replace constructor validation with a prevalidated fixture. |

No removal means there is no replacement assertion, no retired requirement or caller, and no mutation target for a retained assertion that covers removed work. The baseline records the entire suite, 80 subtests, skips and other gate checks; this table does not imply that unlisted cases may be dropped.
