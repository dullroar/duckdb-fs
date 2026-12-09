---
gist: "Read me when: you check a plan with the plan preflight, or CI fails in the plan preflight step."
---

# Plan preflight

The plan preflight checks the files of a plan before a driver runs it. The checker is `scripts/plan_preflight.py`. It is an exact copy of the pinned template file. Do not edit it here.

## Check one plan

```bash
python3 scripts/plan_preflight.py plans/<plan>
```

Replace `<plan>` with the plan folder name. The command exits with 0 when the plan is clean. It prints each problem and exits with a non-zero code when the plan is not clean.

## Check all plans

```bash
python3 scripts/plan_preflight.py --all
```

CI runs this command in the `check` job of `.github/workflows/context.yml`.

## Tests

The upstream tests and fixtures are in `tests/`. Run them with:

```bash
python3 -m unittest discover -s tests -p test_plan_preflight.py
```
