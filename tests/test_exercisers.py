# SPDX-License-Identifier: MIT
"""Rungs 2 and 3: the CP/M exercisers under the ``cpm-minimal`` host.

The programs (GPL-2.0-or-later and unlicensed binaries, run only) live outside
this MIT repository, in the directory named by ``$I8080_EXERCISERS``
(``python scripts/fetch_exercisers.py`` fills it, hash-pinned); the old
gitignored tests/exercisers/ is read when the variable is unset. Without them
these tests skip.
8080PRE and TST8080 take a fraction of a second and run by default. 8080EXM
(the hardware-captured CRCs) is ~2.9 billion instructions: minutes under PyPy,
hours under CPython, so it runs only with ``-m slow``. CPUTEST is proprietary
and fetched only on request; it is also ``slow``.

Each run is also checked against superzazu/8080's published state totals,
converted to its accounting (``CPMResult.superzazu_states``). Those totals are
emulator-derived: they are a detector, and they agree.
"""

from __future__ import annotations

import io
import os
from pathlib import Path

import pytest

from i8080_python import read_trace
from validation.cpm import PROGRAMS, SUPERZAZU_STATES, failures, run_com, trace_com

EXERCISERS = Path(
    os.environ.get("I8080_EXERCISERS") or Path(__file__).resolve().parent / "exercisers"
)
MISSING = "not found in {}; set I8080_EXERCISERS (scripts/fetch_exercisers.py fills it)"


def _run(name: str) -> None:
    path = EXERCISERS / name
    if not path.exists():
        pytest.skip(f"{name} " + MISSING.format(EXERCISERS))
    result = run_com(path.read_bytes(), max_instructions=PROGRAMS[name][0])
    assert failures(name, result.output) == [], result.output
    assert result.superzazu_states == SUPERZAZU_STATES[name]


def test_8080pre() -> None:
    _run("8080PRE.COM")


def test_tst8080() -> None:
    _run("TST8080.COM")


@pytest.mark.slow
def test_8080exm_hardware_crcs() -> None:
    _run("8080EXM.COM")


@pytest.mark.slow
def test_cputest() -> None:
    _run("CPUTEST.COM")


def test_tst8080_trace_accounts_for_the_whole_run() -> None:
    path = EXERCISERS / "TST8080.COM"
    if not path.exists():
        pytest.skip("TST8080.COM " + MISSING.format(EXERCISERS))
    stream = io.StringIO()
    count = trace_com(path.read_bytes(), stream, max_steps=100_000)
    stream.seek(0)
    records = list(read_trace(stream))
    assert count == len(records) == 646
    assert sum(record.states for record in records) == 4_874
