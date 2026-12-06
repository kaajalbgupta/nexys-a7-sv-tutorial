"""Shared cocotb plumbing for every module's testbench.

You don't need to edit this file. It gives you:

  * run_sim(...)          -- pytest-side: build the RTL with Verilator and run the
                             cocotb tests in a tb/test_*.py file (waves always on).
  * start_clock(...)      -- start a free-running clock on a signal.
  * reset(...)            -- hold a reset for N cycles, then release it.
  * setup_clocked(...)    -- start_clock + reset in one call.
  * settle()              -- wait for combinational logic to settle after you
                             drive inputs (for designs with no clock).
  * as_int(...)           -- read a signal as a Python int, with a clear error if
                             it holds X or Z.
  * as_signed(...)        -- same, interpreted as two's complement.
  * todo(msg)             -- marks testbench code you still have to write. It
                             fails the test with "TODO(tb): msg" so an unfinished
                             test can never pass by accident. Delete the call
                             once you've written that part.

Waveforms are written to build/<module>/sim/<test file>/<toplevel>[-<params>]/waves.fst.
`make waves M=<module> [T=<name>]` opens the newest one.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any, Iterable, Mapping

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, ReadOnly, RisingEdge, Timer

ROOT = Path(__file__).resolve().parents[2]
COMMON_TB = Path(__file__).resolve().parent


# --------------------------------------------------------------------------
# Simulator-side helpers (used inside @cocotb.test() functions)
# --------------------------------------------------------------------------


def start_clock(clk, period_ns: float = 10.0):
    """Drive `clk` with a 50% duty-cycle clock. 10 ns = 100 MHz, like the board."""
    return Clock(clk, period_ns, unit="ns").start()


async def reset(clk, rst, cycles: int = 2, active_low: bool = False) -> None:
    """Assert `rst` for `cycles` rising edges of `clk`, then deassert it.

    The board's CPU_RESETN button is active-low; the tutorial designs use an
    active-high synchronous `rst` internally, so the default is active_low=False.
    """
    asserted, released = (0, 1) if active_low else (1, 0)
    rst.value = asserted
    await ClockCycles(clk, cycles)
    rst.value = released
    await RisingEdge(clk)


async def setup_clocked(dut, clk: str = "clk", rst: str | None = "rst",
                        period_ns: float = 10.0, reset_cycles: int = 2,
                        active_low: bool = False) -> None:
    """Start dut.<clk> and (if rst is not None) pulse dut.<rst>."""
    start_clock(getattr(dut, clk), period_ns)
    if rst is not None:
        await reset(getattr(dut, clk), getattr(dut, rst), reset_cycles, active_low)


async def settle(ns: float = 1.0) -> None:
    """Let combinational outputs update after driving inputs (no clock needed)."""
    await Timer(ns, unit="ns")
    await ReadOnly()
    # Leave the read-only phase so the caller can drive inputs again.
    await Timer(1, unit="ps")


def as_int(signal) -> int:
    """Read a signal as an int; fail with a readable message on X/Z."""
    v = signal.value
    if not v.is_resolvable:
        raise AssertionError(f"{signal._path} = {v} contains X or Z")
    return v.to_unsigned()


def as_signed(signal) -> int:
    """Read a signal as a two's-complement int; fail on X/Z."""
    v = signal.value
    if not v.is_resolvable:
        raise AssertionError(f"{signal._path} = {v} contains X or Z")
    return v.to_signed()


class TodoError(AssertionError):
    pass


def todo(msg: str = "") -> None:
    """Placeholder for testbench code you haven't written yet."""
    raise TodoError(f"TODO(tb): {msg}")


# --------------------------------------------------------------------------
# pytest-side helper (used by the test_*_runner() functions)
# --------------------------------------------------------------------------


def _tag(parameters: Mapping[str, Any] | None) -> str:
    if not parameters:
        return ""
    s = "-".join(f"{k}{v}" for k, v in sorted(parameters.items()))
    return "-" + re.sub(r"[^A-Za-z0-9_.-]", "_", s)


def _add_lz4_to_compiler_path() -> None:
    """Verilator's FST writer needs lz4.h. Ubuntu ships only the runtime library,
    so scripts/setup.sh unpacks the liblz4-dev headers into ~/tools/lz4 (no sudo).
    Point g++ at them via CPATH / LIBRARY_PATH. Harmless if lz4 is installed
    system-wide instead."""
    lz4 = Path(os.environ.get("LZ4_PREFIX", Path.home() / "tools" / "lz4" / "usr"))
    for var, sub in (("CPATH", "include"), ("LIBRARY_PATH", "lib/x86_64-linux-gnu")):
        d = str(lz4 / sub)
        parts = [p for p in os.environ.get(var, "").split(os.pathsep) if p]
        if (lz4 / sub).is_dir() and d not in parts:
            os.environ[var] = os.pathsep.join([d, *parts])


def run_sim(test_file: str,
            toplevel: str,
            sources: Iterable[str],
            parameters: Mapping[str, Any] | None = None,
            defines: Mapping[str, Any] | None = None,
            testcase: str | None = None,
            timescale: tuple[str, str] = ("1ns", "1ps")) -> None:
    """Build `sources` with Verilator and run the cocotb tests in `test_file`.

    test_file : pass __file__ from the tb/test_*.py file.
    toplevel  : the SystemVerilog module to simulate.
    sources   : paths relative to the module directory (e.g. "rtl/adder.sv").
    parameters: SystemVerilog parameter overrides, e.g. {"WIDTH": 8}.
    """
    from cocotb_tools.runner import get_runner

    test_path = Path(test_file).resolve()
    tb_dir = test_path.parent
    module_dir = tb_dir.parent
    module_name = module_dir.name
    srcs = [(module_dir / s).resolve() for s in sources]
    for s in srcs:
        if not s.exists():
            raise FileNotFoundError(f"source not found: {s}")

    sim_dir = ROOT / "build" / module_name / "sim" / test_path.stem / (toplevel + _tag(parameters))
    sim_dir.mkdir(parents=True, exist_ok=True)
    waves = sim_dir / "waves.fst"

    _add_lz4_to_compiler_path()
    runner = get_runner(os.environ.get("SIM", "verilator"))
    runner.build(
        sources=srcs,
        hdl_toplevel=toplevel,
        build_dir=sim_dir,
        parameters=dict(parameters or {}),
        defines=dict(defines or {}),
        waves=True,
        # --trace-fst: write FST (compact, fast to open) instead of VCD.
        # -Wno-fatal: warnings are printed but don't stop the simulation;
        #             `make lint` is where warnings must be fixed.
        build_args=["--trace-fst", "--trace-structs", "-Wno-fatal",
                    "-Wno-DECLFILENAME"],
        timescale=timescale,
    )
    runner.test(
        hdl_toplevel=toplevel,
        test_module=test_path.stem,
        test_dir=tb_dir,
        build_dir=sim_dir,
        waves=True,
        test_args=["--trace-file", str(waves)],
        testcase=testcase,
        results_xml=str(sim_dir / "results.xml"),
        extra_env={
            "PYTHONPATH": os.pathsep.join(
                [str(COMMON_TB), str(tb_dir), os.environ.get("PYTHONPATH", "")]
            ),
        },
    )
    print(f"\nwaves: {waves}")
