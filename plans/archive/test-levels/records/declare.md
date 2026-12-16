---
gist: "Read me when: you need the proof that test-levels.toml is valid, that the full level passes and that its evidence is fresh."
---

# Declare record

runner-commit: 866c80f162ca8697a345dbeb5933a33c8434e8ce
validator: ok
full-level: passed
ids: none
ids-reason: scripts/test_docker.sh runs pytest twice (core tests and FUSE mount tests), so one log has two pytest summary lines and no single list of IDs.
verdict: fresh
regression: none

## Notes

- Validator: `python3 -I <runner>/lib/levels.py validate test-levels.toml` printed `levels: ok test-levels.toml`.
- Full check at head `ae70c9d93a4f` (tree `3e88bdee028f`): `python3 -I <runner>/lib/checkpoint.py check . test-levels <scratch>/rt/test-levels HEAD --level full --default-timeout 38` ended with `CHECK PASSED`. Command times: secret guard 0.2 s, context check 0.3 s, plan preflight 0.1 s, `/dev/fuse` check 0.0 s, Docker suite 38.6 s. Total 39.1 s.
- Verdict: `python3 -I <runner>/lib/evidence.py status . test-levels <scratch>/rt/test-levels` printed `verdict fresh`.
- `timeout_minutes = 38`: the step rule is three times the median, at least 30. The audit median is 12.5 s, so the rule gives the floor of 30. The declaration uses 38 to leave room for a cold image build (the first audit run took 38.1 s).
- No regression level. The core tests (`uv run --offline --locked pytest -m 'not integration'`) may run on the host without Docker, but the Bash permission mode refused `uv` in this session, so no time was measured. Next verification: run that command on the host, record its time, and declare a regression level if it is fast.
- IDs: no `ids` key (see `ids-reason`). The audit record keeps `result: fail (ids not read)`. `scripts/test_docker.sh` is unchanged.
- Parity test known differences: the workflow FUSE step loads the module with sudo, the host level only checks the device; `secret_guard.py --range` is `ci_only`; commands that two workflow jobs repeat count once.
- Not run: hosted CI on the exact head. Next verification: the pull request checks.
