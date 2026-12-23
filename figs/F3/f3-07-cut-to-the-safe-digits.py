"""F3, Chapter 7, fig:rep-cut-to-the-safe-digits. Two values with the same uncertainty, and the place where a cut to 2.30 puts them."""

from _f3_07 import MEAN, READ, ruler

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

U, CUT = 0.0009, 2.30                                  # g
VALUES = (("2.3001", "a tenth of the bar"), ("2.3047", "five bars"))
assert [round((float(v) - CUT) / U, 1) for v, _ in VALUES] == [0.1, 5.2] and all(v[:4] == "2.30" for v, _ in VALUES)


@figure("f3-07-cut-to-the-safe-digits", size=(WIDE, 1.95), aspect="auto", kind="graph",
        alt="One axis in grams from 2.298 to 2.307 with a dashed upright line at 2.300. The value 2.3001 with its bar of 0.0009 to each side lies on "
            "the line. The value 2.3047 with the same bar lies far to the right, and an arrow leads from it back to the line.")
def cut_to_the_safe_digits(c):
    f = ph.Frame(c, (2.2982, 2.3066), (0, 3.2))
    ruler(c, f, (2.299, 2.300, 2.301, 2.302, 2.303, 2.304, 2.305, 2.306), [f"{t:.3f}" for t in (2.299, 2.300, 2.301, 2.302, 2.303, 2.304, 2.305, 2.306)])
    c.segment(f(CUT, 0), f(CUT, 3.0), width=0.8, dash="dashed")
    c.text(f(CUT, 3.2), "cut to 2.30", gap=0)
    for y, (words, move) in zip((2.35, 1.0), VALUES, strict=True):
        v = float(words)
        c.segment(f(v - U, y), f(v + U, y), color=MEAN, width=1.3)
        for e in (v - U, v + U):
            c.segment(f(e, y - 0.13), f(e, y + 0.13), color=MEAN, width=1.3)
        c.point(f(v, y), color=READ, r=3.0)
        if v - CUT > U:
            c.arrow(f(v - U - 0.0001, y), f(CUT + 0.00004, y), width=1.2)
            c.text(f((v - U + CUT) / 2, y + 0.33), f"moved by {move}", gap=0)
            c.text(f(v, y + 0.4), f"{words} ± {U}", gap=0)
        else:
            c.text(f(v + U + 0.0002, y), f"{words} ± {U}, moved by {move}", pos="right", gap=0)
    c.text(f(2.3024, -1.0), "mass, g", gap=0)
