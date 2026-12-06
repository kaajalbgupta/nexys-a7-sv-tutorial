"""Expected 7-segment patterns, shared by module 2's and module 6's tests.

TODO(task 4): fill in SEG_N. Each value is the ACTIVE-LOW 7-bit pattern for
seg_n (bit 0 = a ... bit 6 = g). Write them in binary as 0b_gfe_dcba so each
digit is easy to check against the segment drawing in seven_seg_decoder.sv.

To see what you've written, run from the repo root:

    .venv/bin/python m2_combinational/tb/seg_table.py
"""

SEG_N: dict[int, int] = {
    # 0x0: 0b???????,
    # ...
    # 0xF: 0b???????,
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "tb"))
    from sevenseg import render

    for k in range(16):
        print(f"{k:X}:")
        print(render(SEG_N[k]) if k in SEG_N else "  (missing)")
