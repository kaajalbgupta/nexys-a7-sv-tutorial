"""Tests for rom_sync.sv, loaded with the light show in board/show.mem.

Predict the waveform before running: addr counts 0, 1, 2, 3, one per cycle.
Draw addr and data. The first four words of show.mem are 1, 2, 4, 8.
"""
import cocotb

from tbhelpers import ROOT, as_int, mid_cycle, run_sim, setup_clocked, todo

SHOW = ROOT / "m10_memory" / "board" / "show.mem"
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
async def rom_behaviour(dut):
    await start(dut)
    todo("task 2: agree the test cases for the ROM first")


def test_rom_sync():
    # The simulator runs in another folder, so it needs the file's full path
    # (in quotes, because it's a SystemVerilog string).
    run_sim(__file__, "rom_sync", ["rtl/rom_sync.sv"],
            parameters={"WIDTH": 16, "DEPTH": 32, "INIT_FILE": f'"{SHOW}"'})
