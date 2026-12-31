"""Tests for rom_sync.sv, loaded with the light show in board/show.mem.

Predict the waveform before running: addr counts 0, 1, 2, 3, one per cycle.
Draw addr and data. The first four words of show.mem are 1, 2, 4, 8.
"""
import cocotb

from tbhelpers import ROOT, as_int, mid_cycle, run_sim, settle, setup_clocked

SHOW = ROOT / "m6_memory" / "board" / "show.mem"
WORDS = [int(line, 16) for line in SHOW.read_text().split()]


async def start(dut):
    dut.addr.value = 0
    await setup_clocked(dut, rst=None)
    await mid_cycle(dut.clk)


@cocotb.test()
async def smoke_one_word(dut):
    await start(dut)
    dut.addr.value = 5
    await mid_cycle(dut.clk)
    got = as_int(dut.data)
    assert got == WORDS[5], f"address 5: read {got:#06x}, show.mem has {WORDS[5]:#06x}"


@cocotb.test()
async def every_word_one_per_cycle(dut):
    """Step addr through the whole ROM, a new address every cycle."""
    await start(dut)
    for addr, want in enumerate(WORDS):
        dut.addr.value = addr
        await mid_cycle(dut.clk)
        got = as_int(dut.data)
        assert got == want, f"one edge after addr={addr}: data={got:#06x}, show.mem has {want:#06x}"


@cocotb.test()
async def data_changes_only_at_the_edge(dut):
    await start(dut)
    dut.addr.value = 3
    await mid_cycle(dut.clk)
    dut.addr.value = 12
    await settle()
    got = as_int(dut.data)
    assert got == WORDS[3], f"addr changed from 3 to 12, no clock edge yet: data={got:#06x}, want {WORDS[3]:#06x}"
    await mid_cycle(dut.clk)
    got = as_int(dut.data)
    assert got == WORDS[12], f"one edge after addr=12: data={got:#06x}, want {WORDS[12]:#06x}"


def test_rom_sync():
    # The simulator runs in another folder, so it needs the file's full path
    # (in quotes, because it's a SystemVerilog string).
    run_sim(__file__, "rom_sync", ["rtl/rom_sync.sv"],
            parameters={"WIDTH": 16, "DEPTH": 32, "INIT_FILE": f'"{SHOW}"'})
