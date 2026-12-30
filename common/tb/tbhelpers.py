"""Shared cocotb plumbing for every module's testbench.

You don't need to edit this file. It gives you:

  * run_sim(...)          -- pytest-side: build the RTL with Verilator and run the
                             cocotb tests in a tb/test_*.py file (waves always on).
  * start_clock(...)      -- start a free-running clock on a signal.
  * reset(...)            -- hold a reset for N cycles, then release it.
  * mid_cycle(clk, n)     -- advance to the next falling edge (n times). Drive
                             inputs and read outputs there: see its docstring.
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
from cocotb.types import Logic
from cocotb.triggers import ClockCycles, FallingEdge, ReadOnly, RisingEdge, Timer

ROOT = Path(__file__).resolve().parents[2]
COMMON_TB = Path(__file__).resolve().parent


# --------------------------------------------------------------------------
# Simulator-side helpers (used inside @cocotb.test() functions)
# --------------------------------------------------------------------------


def start_clock(clk, period_ns: float = 10.0):
    """Drive `clk` with a 50% duty-cycle clock. 10 ns = 100 MHz, like the board."""
    return Clock(clk, period_ns, unit="ns").start()


async def mid_cycle(clk, n: int = 1) -> None:
    """Advance to the falling edge, n times: the middle of a clock cycle.

    THE TIMING RULE used by every clocked test in this tutorial:
      * Drive inputs at mid-cycle. The design captures them at the next
        rising edge.
      * Read outputs at mid-cycle. Anything a flip-flop changed at the
        previous rising edge is stable by then.
    So "drive, await mid_cycle(clk), check" means "one clock edge happened
    in between". No races, no reasoning about simulator event ordering.
    """
    for _ in range(n):
        await FallingEdge(clk)


async def reset(clk, rst, cycles: int = 2, active_low: bool = False) -> None:
    """Assert `rst` for `cycles` rising edges of `clk`, then release it.

    Returns at mid-cycle with reset released: the next rising edge is the
    first one where the design sees rst inactive.
    The board's CPU_RESETN button is active-low; the tutorial designs use an
    active-high synchronous `rst` internally, so the default is active_low=False.
    """
    asserted, released = (0, 1) if active_low else (1, 0)
    rst.value = asserted
    await ClockCycles(clk, cycles)
    await FallingEdge(clk)
    rst.value = released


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


def _resolved(signal):
    v = signal.value
    if not v.is_resolvable:
        raise AssertionError(f"{signal._path} = {v} contains X or Z")
    return v


def as_int(signal) -> int:
    """Read a signal as an unsigned int; fail with a readable message on X/Z."""
    v = _resolved(signal)
    # 1-bit signals come back as a Logic, wider ones as a LogicArray.
    return int(v) if isinstance(v, Logic) else v.to_unsigned()


def as_signed(signal) -> int:
    """Read a signal as a two's-complement int; fail on X/Z."""
    v = _resolved(signal)
    return -int(v) if isinstance(v, Logic) else v.to_signed()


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
            timescale: tuple[str, str] = ("1ns", "1ps"),
            env: Mapping[str, Any] | None = None) -> None:
    """Build `sources` with Verilator and run the cocotb tests in `test_file`.

    test_file : pass __file__ from the tb/test_*.py file.
    toplevel  : the SystemVerilog module to simulate.
    sources   : paths relative to the module directory (e.g. "rtl/adder.sv").
    parameters: SystemVerilog parameter overrides, e.g. {"WIDTH": 8}.
    env       : extra environment variables for the cocotb test (read them
                with os.environ); also part of the build-directory name.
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

    sim_dir = ROOT / "build" / module_name / "sim" / test_path.stem / (toplevel + _tag(parameters) + _tag(env))
    sim_dir.mkdir(parents=True, exist_ok=True)
    waves = sim_dir / "waves.fst"

    _add_lz4_to_compiler_path()
    runner = get_runner(os.environ.get("SIM", "verilator"))
    build_log, sim_log = sim_dir / "build.log", sim_dir / "sim.log"
    try:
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
            log_file=build_log,
        )
    except (SystemExit, Exception) as e:
        tail = "\n".join(build_log.read_text().splitlines()[-25:]) if build_log.exists() else ""
        raise AssertionError(f"Verilator build failed ({e!r}); log: {build_log}\n{tail}") from None

    results = sim_dir / "results.xml"
    try:
        runner.test(
            hdl_toplevel=toplevel,
            test_module=test_path.stem,
            test_dir=tb_dir,
            build_dir=sim_dir,
            waves=True,
            test_args=["--trace-file", str(waves)],
            testcase=testcase,
            results_xml=str(results),
            log_file=sim_log,
            extra_env={
                "PYTHONPATH": os.pathsep.join(
                    [str(COMMON_TB), str(tb_dir), os.environ.get("PYTHONPATH", "")]
                ),
                **{k: str(v) for k, v in (env or {}).items()},
            },
        )
    except (SystemExit, Exception):
        # SystemExit: some test failed. Other exceptions (RuntimeError): the
        # simulator itself stopped, e.g. on an assertion or $stop in the RTL.
        raise AssertionError(_summarize_failures(results, sim_log, waves)) from None
    print(f"\nwaves: {waves}")


def _summarize_failures(results: Path, sim_log: Path, waves: Path) -> str:
    """Turn cocotb's JUnit XML into one line per test for pytest's summary."""
    import xml.etree.ElementTree as ET

    lines = []
    if results.exists():
        for tc in ET.parse(results).getroot().iter("testcase"):
            fail = tc.find("failure")
            if fail is None:
                fail = tc.find("error")
            if fail is None:
                lines.append(f"  PASS {tc.get('name')}")
            else:
                # First line, plus any lines a test marked with "| " (like a diff).
                first, *rest = (fail.get("message") or fail.get("type") or "").split("\n")
                if "simulation ended prematurely" in first:
                    first = "the simulator stopped before this test finished (see the SIM line below, or the log)"
                lines.append(f"  FAIL {tc.get('name')}: {first}")
                lines += [f"       {l.strip()}" for l in rest if l.strip().startswith("| ")]
    else:
        lines.append("  (no results.xml: the simulation crashed; see the log)")
    # Errors the simulator printed itself (assertions from unique/priority
    # case, $error, $stop) never reach cocotb's results, so show them too.
    if sim_log.exists():
        sim_errors = [l.strip() for l in sim_log.read_text(errors="replace").splitlines()
                      if "%Error" in l and "$stop" not in l and "$finish" not in l]
        lines += [f"  SIM  {l}" for l in sim_errors[:5]]
    return "cocotb tests failed:\n" + "\n".join(lines) + f"\n  log:   {sim_log}\n  waves: {waves}"
