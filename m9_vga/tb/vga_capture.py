"""Frame grabber: decode hsync/vsync/de/RGB into an image, like a monitor would.
Complete: just use it.

    img = await capture_frame(dut)         # PIL.Image, 640x480 RGB
    img.save(png_path(dut, "bars.png"))    # next to the waveform in build/

It needs one pixel per clock cycle (PIX_DIV = 1), which is how the tests run
vga_demo. It waits for the end of a vsync pulse, then collects `height` rows
of `de`-high pixels. Rows with the wrong number of pixels raise an error
that tells you which row was wrong and how wide it was.
"""
from __future__ import annotations

import os
from pathlib import Path

from cocotb.triggers import FallingEdge
from PIL import Image


def _bit(sig) -> int:
    v = sig.value
    return int(v) if v.is_resolvable else -1


async def capture_frame(dut, width: int = 640, height: int = 480,
                        max_cycles: int = 3 * 800 * 525) -> Image.Image:
    rows: list[list[tuple[int, int, int]]] = []
    row: list[tuple[int, int, int]] = []
    prev_vs, in_frame, prev_de = None, False, 0
    for cycle in range(max_cycles):
        await FallingEdge(dut.clk)
        vs = _bit(dut.vsync)
        if not in_frame:
            # start collecting when vsync goes from active (0) back to idle (1)
            if prev_vs == 0 and vs == 1:
                in_frame = True
            prev_vs = vs
            continue
        de = _bit(dut.de)
        if de == 1:
            v = (dut.vga_r.value, dut.vga_g.value, dut.vga_b.value)
            row.append(tuple(int(c) * 17 if c.is_resolvable else 0 for c in v))
        elif prev_de == 1:
            if len(row) != width:
                raise AssertionError(f"row {len(rows)} had {len(row)} pixels, expected {width}")
            rows.append(row)
            row = []
            if len(rows) == height:
                img = Image.new("RGB", (width, height))
                img.putdata([p for r in rows for p in r])
                return img
        prev_de = de
    raise AssertionError(
        f"no complete frame within {max_cycles} cycles "
        f"(saw vsync pulse: {in_frame}, rows collected: {len(rows)})")


def png_path(name: str) -> Path:
    """Where to save a PNG: the simulation's build directory (cocotb runs the
    simulator with that as the results location)."""
    d = Path(os.environ.get("COCOTB_RESULTS_FILE", "results.xml")).resolve().parent
    return d / name
