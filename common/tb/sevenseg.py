"""Draw 7-segment patterns as ASCII art, so failed tests show what you'd see.

seg_n is ACTIVE-LOW with bit 0 = segment a ... bit 6 = segment g (the
convention used throughout this tutorial).
"""


def render(seg_n: int) -> str:
    on = [((seg_n >> i) & 1) == 0 for i in range(7)]  # a..g
    a, b, c, d, e, f, g = on
    return "\n".join([
        " " + ("_" if a else " ") + " ",
        ("|" if f else " ") + ("_" if g else " ") + ("|" if b else " "),
        ("|" if e else " ") + ("_" if d else " ") + ("|" if c else " "),
    ])


def side_by_side(*patterns: int, labels: list[str] | None = None) -> str:
    """Render several patterns next to each other (e.g. got vs expected)."""
    blocks = [render(p).split("\n") for p in patterns]
    out = []
    if labels:
        out.append("  ".join(f"{l:<5}" for l in labels))
    for row in range(3):
        out.append("  ".join(f"{b[row]:<5}" for b in blocks))
    return "\n".join(out)
