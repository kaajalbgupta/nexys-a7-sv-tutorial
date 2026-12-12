"""Tests for full_adder.sv.

Predict the waveform before running: step {a, b, cin} from 000 to 111 and
sketch s and cout. Which rows look like XOR, and which like majority?
"""
import cocotb

from tbhelpers import as_int, run_sim, settle


@cocotb.test()
async def truth_table(dut):
    for v in range(8):
        a, b, cin = (v >> 2) & 1, (v >> 1) & 1, v & 1
        dut.a.value, dut.b.value, dut.cin.value = a, b, cin
        await settle()
        want_cout, want_s = divmod(a + b + cin, 2)
        got_s, got_cout = as_int(dut.s), as_int(dut.cout)
        assert (got_s, got_cout) == (want_s, want_cout), \
            f"a={a} b={b} cin={cin}: s={got_s} cout={got_cout}, want s={want_s} cout={want_cout}"


def test_full_adder():
    run_sim(__file__, "full_adder", ["rtl/full_adder.sv"])
