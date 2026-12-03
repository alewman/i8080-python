<!-- SPDX-License-Identifier: MIT -->
# Status

Every rung, its command, its count, and the commit and date it was measured (charter
methodology, "Documents"). Tier: `x-python`, the reference Intel 8080A core. The numbers are
taken from [validation.md](validation.md) as it stands; this file re-measures nothing except
the quick suite (the "today" row). The hashes are main's since the history rewrite of
2026-11-21 (validation.md, "Certification record", says how each was matched to the record's old
one). No core source changed between `f1b2f7f` and `33ac4cb`; issue 0001 (`dfc99e7`, interrupt
corners met by invaders-python) came after and is not covered by the certification rows.

## Rungs

The exercisers moved out of `tests/exercisers/` on 2026-12-03 (licence clean-up,
docs/provenance.md): set `I8080_EXERCISERS` to their directory and read
`tests/exercisers/X.COM` below as `$I8080_EXERCISERS/X.COM`; without it the
exerciser tests skip.

| Rung | Command | Count | Commit, date |
| --- | --- | --- | --- |
| Quick suite, today | `pytest -q` | 1,355 passed, 2 deselected; CPython 3.14.4 | `93e95c2` (the SPDX headers), 2026-12-02 |
| 1, 2, 4. Per-opcode tests (Intel's table, DOC), `8080PRE`, `TST8080`, 18 lifecycle tests, the readability contract | `pytest -q` | 1,354 passed (CPython 3.14.4, PyPy 7.3.20) | `f1b2f7f`, 2026-09-21 |
| 2. `8080PRE.COM` | `python -m validation.cpm tests/exercisers/8080PRE.COM` | `8080 Preliminary tests complete`; 1,058 instructions, 7,787 states | `f1b2f7f`, 2026-09-21 |
| 2. `TST8080.COM` | `python -m validation.cpm tests/exercisers/TST8080.COM` | `CPU IS OPERATIONAL`; 646 instructions, 4,874 states | `f1b2f7f`, 2026-09-21 |
| 3. `8080EXM.COM`, CRCs from 13 real 8080A chips (MEASURED, hardware-captured) | `python -m validation.cpm tests/exercisers/8080EXM.COM` (PyPy) | 25 of 25 CRCs; 2,919,050,143 instructions, 23,803,375,621 states (PyPy 159.2 s) | `f1b2f7f`, 2026-09-21; in CI at `fbc099c`, 2026-10-05 (25 of 25, PyPy 3.11.16, 299 s) |
| 3. `CPUTEST.COM` (opt-in, proprietary, not fetched by default) | `python -m validation.cpm tests/exercisers/CPUTEST.COM` | `CPU TESTS OK`; 33,970,946 instructions | `f1b2f7f`, 2026-09-21 |
| 5. MAME 0.285 `invaders` lockstep, 60 frames (emulator tier, a detector) | `python -m validation.mame_lockstep tests/mame_traces/run60/error.log` | 230,313 instructions and 102 interrupt acceptances identical | `f1b2f7f`, 2026-09-21; re-verified at `33ac4cb`, 2026-10-04 (byte-identical trace from `$MAME_ROMPATH`) |
