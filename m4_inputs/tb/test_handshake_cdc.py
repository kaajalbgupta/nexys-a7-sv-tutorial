"""Tests for handshake_cdc.sv: arbitrary values crossing from a 10 ns clock
to a dst clock that is slower (15.4 ns) or faster (6.3 ns), at a random phase.

Predict before running: src_data changes on every src_clk edge for a while.
How many of those values can reach dst_data, and what limits it?
"""
import random

import cocotb
import pytest
from cocotb.triggers import FallingEdge, Timer

from tbhelpers import as_int, run_sim
from twoclock import SRC_NS, Watcher, dst_period_from_env, start_two_clocks


@cocotb.test()
async def values_crossing(dut):
    width = len(dut.src_data)
    dst_ns = dst_period_from_env()
    rng = random.Random(width * 1000 + round(dst_ns * 10) + 1)
    clocks = await start_two_clocks(dut, dst_ns, seed=rng.getrandbits(32))

    crossing = Watcher(clocks, dut.crossing, "src")
    out = Watcher(clocks, dut.dst_data, "dst")
    assert out.value == 0, f"after reset dst_data = {out.value:#x}, want 0"
    settle_ns = 20 * max(SRC_NS, dst_ns)

    sent = [0]          # every value src_data has held, in order
    used = 0            # index in `sent` of the value dst_data shows now
    checked_outputs = 0

    def value_at(changes, t):
        """The value a watched signal had just before time t."""
        v = changes[0][1]
        for tc, vc in changes:
            if tc >= t:
                break
            v = vc
        return v

    def check_outputs():
        """Each new dst_data value must be the steady value of `crossing` at
        that moment, and a later value of src_data than the previous one."""
        nonlocal used, checked_outputs
        for t, v in out.changes[checked_outputs + 1:]:
            # 1. Taken from `crossing`, which was steady around that edge.
            before = [tc for tc, _ in crossing.changes if tc <= t]
            after = [tc for tc, _ in crossing.changes if tc > t]
            held = value_at(crossing.changes, t)
            assert v == held, (
                f"dst_data became {v:#x} at {clocks.describe(t)}, but crossing held {held:#x}")
            last_change = before[-1] if before else None
            assert last_change is None or t - last_change >= clocks.dst_ps, (
                f"dst_data took {v:#x} at {clocks.describe(t)}, only "
                f"{(t - last_change) / 1000:.1f} ns after crossing changed: the dst side "
                f"may sample crossing while its bits are still settling")
            if after:
                assert after[0] - t >= clocks.src_ps, (
                    f"crossing changed {(after[0] - t) / 1000:.1f} ns after dst_data took "
                    f"{v:#x}: too soon, the dst side might still be sampling it")
            # 2. A value src_data really had, no earlier than the last one.
            try:
                used = sent.index(v, used + 1)
            except ValueError:
                assert False, (f"dst_data = {v:#x} at {clocks.describe(t)}: not a value "
                               f"src_data had after the previous one ({sent[used]:#x})")
        checked_outputs = len(out.changes) - 1

    for burst in range(40):
        # A burst of changes: every cycle, or holding each value a while.
        hold_max = rng.choice([1, 3, 10])
        for _ in range(rng.randint(5, 40)):
            await FallingEdge(dut.src_clk)
            v = rng.getrandbits(width)
            dut.src_data.value = v
            sent.append(v)
            for _ in range(rng.randint(1, hold_max) - 1):
                await FallingEdge(dut.src_clk)
        await Timer(settle_ns, unit="ns")
        crossing.check()
        out.check()
        check_outputs()
        got = as_int(dut.dst_data)
        assert got == sent[-1], (
            f"burst {burst}: src_data stopped at {sent[-1]:#x} {settle_ns:.0f} ns ago, "
            f"but dst_data is {got:#x}")

    transfers = len(out.changes) - 1
    assert transfers > 80, f"coverage: only {transfers} values reached dst_data"


@pytest.mark.parametrize("dst_ns", [15.4, 6.3])
def test_handshake_cdc(dst_ns):
    run_sim(__file__, "handshake_cdc", ["rtl/sync2.sv", "rtl/handshake_cdc.sv"],
            parameters={"WIDTH": 8}, env={"DST_NS": dst_ns})
