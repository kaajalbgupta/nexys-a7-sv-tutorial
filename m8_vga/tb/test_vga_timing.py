"""Tests for vga_timing.sv with a tiny screen so frames are short:
H: ACTIVE 8, FP 2, SYNC 3, BP 1 (total 14)   V: ACTIVE 4, FP 1, SYNC 2, BP 1 (total 8)

Predict the waveform BEFORE running: draw sx, de and hsync for two full lines
with pix_en = 1 every cycle. Then draw sy and vsync for one frame. At which
sx does hsync go low? At which sy does vsync go low?
"""
import os

import cocotb
import pytest
from cocotb.triggers import FallingEdge

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo

P = dict(H_ACTIVE=8, H_FP=2, H_SYNC=3, H_BP=1, V_ACTIVE=4, V_FP=1, V_SYNC=2, V_BP=1)
H_TOTAL = P["H_ACTIVE"] + P["H_FP"] + P["H_SYNC"] + P["H_BP"]
V_TOTAL = P["V_ACTIVE"] + P["V_FP"] + P["V_SYNC"] + P["V_BP"]


async def pix_en_driver(dut, every: int):
    """pix_en = 1 one cycle in `every` (every=1: always on)."""
    n = 0
    while True:
        dut.pix_en.value = 1 if n % every == 0 else 0
        n += 1
        await FallingEdge(dut.clk)


async def record_pixels(dut, n_pixels: int) -> list[dict]:
    """Sample all outputs on the next n_pixels cycles where pix_en = 1."""
    out = []
    while len(out) < n_pixels:
        if as_int(dut.pix_en):
            out.append({k: as_int(getattr(dut, k)) for k in
                        ("sx", "sy", "de", "hsync", "vsync", "frame_start")})
        await mid_cycle(dut.clk)
    return out


@cocotb.test()
async def smoke_syncs_toggle(dut):
    dut.pix_en.value = 0
    await setup_clocked(dut)
    dut.pix_en.value = 1
    px = await record_pixels(dut, 2 * H_TOTAL * V_TOTAL)
    lows_h = sum(1 - p["hsync"] for p in px)
    lows_v = sum(1 - p["vsync"] for p in px)
    assert lows_h > 0 and lows_v > 0, f"over 2 frames: hsync low {lows_h} px, vsync low {lows_v} px"


@cocotb.test()
async def timing_exact(dut):
    dut.pix_en.value = 0
    await setup_clocked(dut)
    every = int(os.environ.get("PIX_EVERY", "1"))
    cocotb.start_soon(pix_en_driver(dut, every))
    px = await record_pixels(dut, 3 * H_TOTAL * V_TOTAL)
    # TODO(task 1): from `px`, check every convention listed in vga_timing.sv:
    #   - sx counts 0..H_TOTAL-1 and wraps; sy advances exactly when sx wraps
    #   - de == (sx < H_ACTIVE and sy < V_ACTIVE)
    #   - hsync low for exactly H_SYNC pixels per line, starting at the sx you
    #     predicted; vsync low for exactly V_SYNC whole lines
    #   - frame_start exactly once per frame, at (0, 0)
    # Tip: write each check as a small function over the list; reuse them.
    todo(f"check timing ({len(px)} pixels recorded; first: {px[0]})")


@pytest.mark.parametrize("pix_every", [1, 4])
def test_vga_timing(pix_every):
    # pix_every isn't an RTL parameter: it reaches the cocotb test as an
    # environment variable, so the same RTL is checked at both pixel rates.
    run_sim(__file__, "vga_timing", ["rtl/vga_timing.sv"], parameters=P,
            env={"PIX_EVERY": pix_every})
