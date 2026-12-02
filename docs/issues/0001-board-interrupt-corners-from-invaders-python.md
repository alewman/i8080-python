<!-- SPDX-License-Identifier: MIT -->
# 0001: interrupt corners a board meets (from invaders-python M1)

Raised 2026-12-02 by `invaders-python` milestone 1 (the Taito / Midway 8080 bitmap board,
the core's first board, pinning `944cbd7`). Status: **open**. Nothing here is a wrong
result: the board passes 1,200 frames of `invaders` in lockstep with MAME 0.285 through the
public API. These are corners the core leaves to its host without saying so; a board
should not have to guess them.

## 1. The INTE output's timing within EI

The board's INT flip-flop takes the CPU's INTE output at each trigger (MAME's model of the
Midway board). The core exposes INTE as the attribute `inte`, which `EI` sets at once while
`_ei_delay` holds acceptance off for one instruction. A board therefore sees the INTE pin
rise at the end of `EI`. Intel's manual [UM ch. 2] says interrupts are enabled "following
the execution of the next instruction"; whether the INTE *pin* rises at EI or one
instruction later is not stated in the core's documents. MAME agrees with the core (the
lockstep matches), which is OBSERVED, not hardware.

Ask: document which it is and on what evidence (docs/timing.md), as a HYPOTHESIS if
nothing better exists, with the experiment (a scope on pin 16 during EI; Intel's state
diagrams).

## 2. Seeing an acceptance, and the vector at acknowledge time

A board forms the vector from its counters at acknowledge time and must clear its INT
flip-flop on acknowledge. The core has no acknowledge callback: the host supplies the byte
with `request_interrupt()` *before* `step()` and learns afterwards that it was taken
because `interrupt_pending` went false. That works (acceptance happens at the start of
the step, so "now" is the acknowledge time), but it is implicit; i8080-python's own rung-5
host instead predicts acceptance through `capture_state().ei_delay`, a heavier route.

Ask: a documented way to tell what `step()` did (for example `step()`'s boundary kind, as
`DebugSession` already has, or an `accepts_interrupt()` predicate), and a sentence in the
README on the intended pattern.

## 3. Where INT is sampled

The core accepts at a boundary if INT is pending when `step()` begins. Intel samples INT
during the last state of an instruction, so on hardware a request raised in that last
state may be too late. With whole-state boards (128 states a line here) the difference is
one state, and it decides the instruction an interrupt lands after: in invaders-python's
lockstep, MAME's one-state-early trigger moves 279 of 2,382 acceptances by one
instruction. A board specifies its own trigger timing (invaders-python marks it
HYPOTHESIS), but the core should state its sampling contract.

Ask: state in docs/timing.md what "pending at the boundary" corresponds to on the chip,
with its evidence tag.

## Repro

```sh
cd invaders-python   # commit 753c26d
MAME_ROMPATH=... python -I scripts/mame_trace.py --frames 60
python -m validation.m1_gate                # PASS; E1 lists the moved acceptances
python -m validation.mame_lockstep reference/mame/invaders-trace-60f/run.log --exact
```

Not fixed in the board (charter: fixes start in the core).
