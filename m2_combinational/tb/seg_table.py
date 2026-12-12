"""Expected 7-segment patterns, shared by module 2's and module 6's tests.

TODO(task 4): fill in SEG_N: digit 0-7 -> the ACTIVE-LOW 7-bit seg_n
pattern (bit 0 = segment a ... bit 6 = segment g). Module 6 needs 0-F; you'll
add 0x8-0xF then.

To see what you've written, run from the repo root:

    .venv/bin/python m2_combinational/tb/seg_table.py
"""

SEG_N: dict[int, int] = {
    0: 0b1000000,
    1: 0b1111001,
    2: 0b0100100,
    3: 0b0110000,
    4: 0b0011001,
    5: 0b0010010,
    6: 0b0000010,
    7: 0b1111000,
}

if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "tb"))
    from sevenseg import render

    for k in range(max(8, len(SEG_N))):
        print(f"{k:X}:")
        print(render(SEG_N[k]) if k in SEG_N else "  (missing)")
