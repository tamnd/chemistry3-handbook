"""Q1, Chapter 1, fig:col-positron. Hydrogen and positronium: where the point at rest is, and what the two partners pay."""

from _q1 import GREY, KINETIC, STRUT, TOTAL, page
from _q1_01 import RY

from chb.figlib import WIDE, figure

assert round(RY / 2, 3) == 6.803
ROWS = ((4.3, 3.0, "hydrogen", "13.6 eV"), (1.7, 6.0, "positronium", "6.8 eV"))


@figure("q1-01-positron-as-a-nucleus", size=(WIDE, 2.3), kind="particles", aspect="auto",
        alt="Above, hydrogen: a proton and an electron, and the point at rest lies on the proton. Below, positronium: a positron and an "
            "electron at twice the distance, with the point at rest in the middle and equal arrows of motion on both.")
def positron(c):
    page(c, WIDE, 2.3)
    x0 = 3.1
    for y, d, name, e in ROWS:
        a, b = (x0, y), (x0 + d, y)
        m = a if name == "hydrogen" else ((a[0] + b[0]) / 2, y)
        c.text((0.1, y), STRUT + name, pos="right", gap=0)
        c.segment(a, b, color=GREY, width=0.8, dash="dashed")
        big = 0.3 if name == "hydrogen" else 0.2
        c.circle(a, big, color=None, fill=TOTAL)
        c.text(a, "+", pos="center", color="white")
        c.circle(b, 0.2, color=KINETIC, width=1.1, fill="white")
        c.text(b, "$-$", pos="center", color=KINETIC, size="footnotesize")
        c.segment((b[0], y + 0.25), (b[0], y + 1.0), color=KINETIC, width=1.3, arrow="->")
        if name != "hydrogen":
            c.segment((a[0], y - 0.25), (a[0], y - 1.0), color=KINETIC, width=1.3, arrow="->")
        cross = (m[0], y)
        for s in (1, -1):
            c.segment((cross[0] - 0.13, y - 0.13 * s), (cross[0] + 0.13, y + 0.13 * s), color="#F59E0B", width=1.6)
        c.text((cross[0] if name != "hydrogen" else cross[0], y - 0.3), "at rest", pos="below", gap=4, size="footnotesize", color="#92400E")
        c.text(((a[0] + b[0]) / 2 + (0 if name == "hydrogen" else 1.4), y), f"{52.9 * d / 3:.0f} pm", pos="above", gap=3, size="footnotesize")
        c.text((10.7, y - 0.75), STRUT + e, pos="left", gap=0)
