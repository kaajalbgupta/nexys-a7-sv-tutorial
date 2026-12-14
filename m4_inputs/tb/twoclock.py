"""Two-clock test infrastructure for the clock-domain-crossing tests (task 7).

The DUT has src_clk/src_rst/src_data and dst_clk/dst_rst/dst_data, plus an
internal register `crossing` (the bits that go from one domain to the other).

    clocks = await start_two_clocks(dut, dst_ns)   # both running, both reset
    watch  = Watcher(clocks, dut.crossing, "src")     # records every change

Timing rule, as everywhere else: the test drives src_data at src_clk falling
edges, so the design sees each value at the next src_clk rising edge.
"""
import os
import random

from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, Timer, ValueChange
from cocotb.utils import get_sim_time

import cocotb

from tbhelpers import as_int

SRC_NS = 10.0   # the board's 100 MHz clock


def dst_period_from_env() -> float:
    """The test file is run once per dst clock period (see run_sim's env=)."""
    return float(os.environ.get("DST_NS", "15.4"))


def now_ps() -> int:
    return int(get_sim_time(unit="ps"))


class TwoClocks:
    """Both clocks' periods and first rising edges, in ps, so the tests can
    tell exactly whether a moment is a rising edge of either clock."""

    def __init__(self, dut, dst_ns: float, phase_ns: float):
        self.dut = dut
        self.src_ps = round(SRC_NS * 1000)
        self.dst_ps = round(dst_ns * 1000)
        self.src_t0 = now_ps()
        self.dst_t0 = self.src_t0 + round(phase_ns * 1000)

    def is_edge(self, which: str, t: int) -> bool:
        t0, p = (self.src_t0, self.src_ps) if which == "src" else (self.dst_t0, self.dst_ps)
        return t >= t0 and (t - t0) % p == 0

    def describe(self, t: int) -> str:
        return (f"t={t / 1000:.3f} ns (src edge {(t - self.src_t0) / self.src_ps:.2f}, "
                f"dst edge {(t - self.dst_t0) / self.dst_ps:.2f})")


async def start_two_clocks(dut, dst_ns: float, seed: int = 0) -> TwoClocks:
    """Start src_clk (10 ns) and dst_clk (dst_ns, at a random phase), hold
    both resets for a few cycles of each clock, then release each one at a
    falling edge of its own clock."""
    rng = random.Random(seed)
    dut.src_data.value = 0
    dut.src_rst.value = 1
    dut.dst_rst.value = 1
    phase_ns = round(rng.uniform(0.3, dst_ns - 0.3), 1)
    clocks = TwoClocks(dut, dst_ns, phase_ns)
    # Periods in whole ps, so edge times are exact integers.
    Clock(dut.src_clk, clocks.src_ps, unit="ps").start()
    dut.dst_clk.value = 1  # dst rising edges are then at dst_t0 + k * dst_ps

    async def start_dst():
        await Timer(clocks.dst_t0 - clocks.src_t0, unit="ps")
        Clock(dut.dst_clk, clocks.dst_ps, unit="ps").start()

    cocotb.start_soon(start_dst())
    await Timer(4 * max(SRC_NS, dst_ns) + phase_ns, unit="ns")

    async def release(clk, rst):
        await FallingEdge(clk)
        rst.value = 0

    a = cocotb.start_soon(release(dut.src_clk, dut.src_rst))
    b = cocotb.start_soon(release(dut.dst_clk, dut.dst_rst))
    await a
    await b
    return clocks


class Watcher:
    """Record every change of `sig` as (time_ps, value), and fail as soon as
    it changes at a moment that isn't a rising edge of its own clock."""

    def __init__(self, clocks: TwoClocks, sig, domain: str):
        self.clocks, self.sig, self.domain = clocks, sig, domain
        self.changes: list[tuple[int, int]] = [(now_ps(), as_int(sig))]
        self.error: str | None = None
        self.task = cocotb.start_soon(self._run())

    @property
    def value(self) -> int:
        return self.changes[-1][1]

    async def _run(self):
        name = self.sig._name
        while True:
            await ValueChange(self.sig)
            t, v = now_ps(), as_int(self.sig)
            if v == self.changes[-1][1]:
                continue
            if not self.clocks.is_edge(self.domain, t) and self.error is None:
                self.error = (f"{name} changed {self.changes[-1][1]:#x} -> {v:#x} at "
                              f"{self.clocks.describe(t)}, which isn't a {self.domain}_clk "
                              f"rising edge: it must come straight from a {self.domain}_clk flip-flop")
            self.changes.append((t, v))

    def check(self):
        assert self.error is None, self.error

    def stop(self):
        self.task.cancel()
