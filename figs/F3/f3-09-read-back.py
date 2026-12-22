"""F3, Chapter 9, fig:fit-read-back. The crossing of the reading of C05 with the line, much enlarged, with both bands."""

import math

from _f3_09 import CYL, CYL_S, LINE, REST, SO2, frame, near, straight, tint

from chb.figlib import WIDE, figure

X0 = (CYL - SO2.a) / SO2.b
HEIGHT = SO2.u * math.sqrt(1 / 5 + (X0 - SO2.xm) ** 2 / SO2.sxx)      # the doubt of the line, along y
READING = CYL_S / math.sqrt(21)                                       # the doubt of the mean of 21 readings
BOTH = math.hypot(HEIGHT, READING) / SO2.b
assert near(HEIGHT / SO2.b, 0.016, 3) and near(READING / SO2.b, 0.016, 3) and near(BOTH, 0.023, 3)


@figure("f3-09-read-back", size=(WIDE, 2.9), kind="graph",
        alt="The surroundings of the crossing point, enlarged. A level band for the reading, 0.9915 to 0.9921, crosses a rising band "
            "for the line. Where they cross, dashed lines go down to the axis and mark 49.498 to 49.544, with 49.521 in "
            "the middle.")
def read_back(c):
    lo, hi, y0, y1 = 49.42, 49.62, 0.9890, 0.9945
    f = frame(c, (lo, hi), (y0, y1), (0, 0, 9.0, 6.0), x="x", y="y", xunit="µmol/mol", xticks=(49.45, 49.50, 49.55, 49.60),
              yticks=(0.990, 0.991, 0.992, 0.993, 0.994), grid=False, xat=y0)
    a, b = SO2.a, SO2.b
    c.polygon([f(lo, CYL - READING), f(hi, CYL - READING), f(hi, CYL + READING), f(lo, CYL + READING)], fill=tint(REST, 0.82),
              color=tint(REST, 0.82), width=0.2)
    c.polygon([f(lo, a + b * lo - HEIGHT), f(hi, a + b * hi - HEIGHT), f(hi, a + b * hi + HEIGHT), f(lo, a + b * lo + HEIGHT)],
              fill=tint(LINE, 0.75), color=tint(LINE, 0.75), width=0.2)
    straight(f, a, b, lo, hi)
    c.segment(f(lo, CYL), f(X0, CYL), color=REST, width=1.0)
    c.arrow(f(X0, CYL), f(X0, y0 + 0.00004), color=REST, width=1.0)
    for s in (-1, 1):
        c.segment(f(X0 + s * BOTH, CYL), f(X0 + s * BOTH, y0), color=REST, width=0.8, dash="dashed")
    c.text(f(49.425, CYL + READING), "the reading", pos="above right", color=REST, gap=2)
    c.text(f(49.592, 0.99325), "the line", pos="above left", color=LINE, gap=6)
    c.label(f(X0 + BOTH, 0.9896), r"49.521 \pm 0.023", pos="right", color=REST, gap=4)
