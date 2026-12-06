"""Expected 7-segment patterns, shared by module 2's and module 6's tests.

TODO(task 4): fill in SEG_N. Each value is the ACTIVE-LOW 7-bit pattern for
seg_n (bit 0 = a ... bit 6 = g). Write them in binary as 0b_gfe_dcba so each
digit is easy to check against the segment drawing in seven_seg_decoder.sv.

Run `python -c "import sys; sys.path[:0]=['common/tb','m2_combinational/tb'];
import seg_table, sevenseg; [print(hex(k)); print(sevenseg.render(v)) for k, v in seg_table.SEG_N.items()]"`
from the repo root (or just let the test print them) to see what you wrote.
"""

SEG_N: dict[int, int] = {
    # 0x0: 0b???????,
    # ...
    # 0xF: 0b???????,
}
