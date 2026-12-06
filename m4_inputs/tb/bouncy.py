"""A simulated mechanical button, and a pulse counter. Complete: just use them.

bouncy_press() drives a signal the way a real push-button does: when pressed it
toggles a few times at random intervals before settling at 1, stays down for a
while, then bounces again on release before settling at 0. Transitions happen
at random times that are NOT aligned to the clock, like a real button.
"""
from __future__ import annotations

import random

import cocotb
from cocotb.triggers import FallingEdge, Timer


async def _bounce_to(sig, final: int, bounces: int, max_gap_ns: float,
                     rng: random.Random) -> None:
    level = 1 - final
    for _ in range(bounces):
        level ^= 1
        sig.value = level
        await Timer(rng.randint(1000, int(max_gap_ns * 1000)), unit="ps")
    sig.value = final


async def bouncy_press(sig, *, bounces: int = 7, max_gap_ns: float = 60.0,
                       hold_ns: float = 2000.0, rng: random.Random | None = None,
                       release: bool = True, settle_after_ns: float = 2000.0) -> None:
    """One full press (and, by default, release) with contact bounce.

    bounces    : transitions before the signal settles (each edge, both ways)
    max_gap_ns : longest time between bounce transitions (shortest is 1 ns)
    hold_ns    : how long the button stays settled-down before release
    settle_after_ns : quiet time after release before returning
    With the 10 ns test clock, max_gap_ns=60 means blips up to ~6 cycles long.
    """
    rng = rng or random.Random(1)
    await _bounce_to(sig, 1, bounces, max_gap_ns, rng)
    await Timer(hold_ns, unit="ns")
    if release:
        await _bounce_to(sig, 0, bounces, max_gap_ns, rng)
        await Timer(settle_after_ns, unit="ns")


async def clean_press(sig, *, hold_ns: float = 2000.0, settle_after_ns: float = 2000.0) -> None:
    """An ideal button with no bounce."""
    sig.value = 1
    await Timer(hold_ns, unit="ns")
    sig.value = 0
    await Timer(settle_after_ns, unit="ns")


class PulseCounter:
    """Counts clock cycles where `sig` is 1, sampled at mid-cycle.

        pc = PulseCounter(dut.clk, dut.press)   # starts counting immediately
        ...
        assert pc.count == 3
        pc.history  # list of (cycle_index, value) for every cycle, if you
                    # need to look at timing
    """

    def __init__(self, clk, sig):
        self.clk, self.sig = clk, sig
        self.count = 0
        self.cycle = 0
        self.history: list[tuple[int, int]] = []
        self.rises: list[int] = []   # cycles where sig went 0 -> 1
        self.falls: list[int] = []   # cycles where sig went 1 -> 0
        self._task = cocotb.start_soon(self._run())

    async def _run(self):
        prev = 0
        while True:
            await FallingEdge(self.clk)
            v = self.sig.value
            v = int(v) if v.is_resolvable else 0
            self.history.append((self.cycle, v))
            if v:
                self.count += 1
            if v and not prev:
                self.rises.append(self.cycle)
            if prev and not v:
                self.falls.append(self.cycle)
            prev = v
            self.cycle += 1

    def stop(self):
        self._task.cancel()
