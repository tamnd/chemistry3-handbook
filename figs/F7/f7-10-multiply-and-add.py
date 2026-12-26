"""F7, Chapter 10, fig:cmb-multiply-and-add. The sum over the six moves of ammonia, line by line."""

from _f7_10 import ARRIVES, HYDROGEN, MIRROR, PAPER, ROWS, SAME, SHADE, TURN, M, page, row, square, total
from chb.figlib import FULL, figure

NAMES = (("E", SAME), ("C_3", TURN), ("C_3^2", TURN), (r"\sigma_1", MIRROR), (r"\sigma_2", MIRROR), (r"\sigma_3", MIRROR))
COLUMN = (0, 1, 1, 2, 2, 2)


def words(values):
    """2, -1, -1 gives 2s_1 - s_2 - s_3."""
    out = ""
    for k, x in enumerate(round(v) for v in values):
        if x:
            out += ("-" if x < 0 else "+" if out else "") + (str(abs(x)) if abs(x) > 1 else "") + f"s_{k + 1}"
    return out or "0"


@figure("f7-10-multiply-and-add", size=(FULL, 2.0), kind="drawing",
        alt="A table with the six moves of ammonia. The first line shows where the cloud arrives: s1, s2, s3, s1, s3, s2. The line of A1 has six ones, and its sum is 2 s1 plus 2 s2 plus 2 s3. The line of A2 has 1, 1, 1, minus 1, minus 1, minus 1, and its sum is 0. The line of E has 2, minus 1, minus 1, 0, 0, 0, and its sum is 2 s1 minus s2 minus s3.")
def add(c):
    page(c, FULL, 2.0)
    x, y, w, h = 2.6, 4.75, 1.13, 0.8
    c.text((x - 0.2, y - 0.5 * h), "move", pos="left", gap=0, size="small", color="mutedtext")
    c.text((x - 0.2, y - 1.5 * h), "the cloud is on", pos="left", gap=0, size="small", color="mutedtext")
    for k, ((name, ink), to) in enumerate(zip(NAMES, ARRIVES, strict=True)):
        c.label((x + (k + 0.5) * w, y - 0.5 * h), name, pos="center", color=ink)
        square(c, (x + k * w + 0.05, y - 2 * h + 0.05), (x + (k + 1) * w - 0.05, y - h - 0.05), color=None, fill=PAPER)
        c.label((x + (k + 0.5) * w, y - 1.5 * h), f"s_{to + 1}", pos="center")
    end = x + 6 * w
    c.segment((x - 1.0, y - 2.1 * h), (13.2, y - 2.1 * h), width=0.9)
    c.text((end + 1.55, y - 1.5 * h), "the sum")
    for i, r in enumerate(ROWS["C3v"]):
        at = y - (i + 2.65) * h
        c.label((x - 0.6, at), row(r), pos="center")
        for k, col in enumerate(COLUMN):
            n = ROWS["C3v"][r][col]
            c.text((x + (k + 0.5) * w, at), str(n).replace("-", M), color="muted" if n == 0 else "ink")
        square(c, (end + 0.15, at - 0.33), (13.25, at + 0.33), color=None, fill=SHADE)
        c.label((end + 1.68, at), words(total("C3v", HYDROGEN, r)), pos="center")
