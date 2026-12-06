"""Expected 7-segment patterns, shared by module 2's and module 6's tests.

TODO(task 4): fill in SEG_N: hex digit -> the ACTIVE-LOW 7-bit seg_n
pattern (bit 0 = segment a ... bit 6 = segment g).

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
