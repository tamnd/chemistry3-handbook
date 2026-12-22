"""F3, Chapter 8, fig:two-two-ranges. Two gaps with their ranges for 95 percent."""

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, GAP, GLOBE_GAP, GLOBE_U, WEIGHINGS, freedom, gap_of, limit_of_t

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

OLD = [m for d, g, e, m in sorted(WEIGHINGS) if g == "air" and d < "1893"]
assert len(OLD) == 5
G, U, T = gap_of(OLD, FROM_AIR)
assert (f"{1000 * G:.3f}", f"{1000 * U:.3f}", f"{T:.1f}", f"{freedom(OLD, FROM_AIR):.1f}") == ("-0.139", "0.065", "-2.1", "9.7")
SMALL = [1000 * (G + k * limit_of_t(0.05, 9) * U) for k in (-1, 1)]
LARGE = [1000 * (GLOBE_GAP + k * limit_of_t(0.05, 7) * GLOBE_U) for k in (-1, 1)]
assert [f"{v:.2f}" for v in SMALL] == ["-0.29", "0.01"] and [f"{v:.1f}" for v in LARGE] == ["9.5", "11.8"]
assert limit_of_t(0.05, freedom(COMPOUNDS, FROM_AIR)) < limit_of_t(0.05, 7)


@figure("f3-08-two-ranges", size=(WIDE, 1.5), aspect="auto", kind="graph",
        alt="An axis from minus 2 to 13 milligrams with a line at zero. The upper range, air against compounds, goes from 9.5 to "
            "11.8. The lower one, air against the air of 1892, is a tiny bar just below zero.")
def two_ranges(c):
    f = ph.Frame(c, (-2.3, 13.3), (0, 3))
    c.path([f(-2, 0), f(13, 0)], width=0.8)
    c.path([f(0, 0), f(0, 2.9)], width=0.6, color="muted", dash="dashed")
    for v in range(-2, 13, 2):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v).replace("-", "\u2212"), pos="below", gap=3)
    c.text(f(5.5, -1.05), "gap, mg", pos="center")
    for y, (a, b), m, colour in ((2.1, LARGE, 1000 * GLOBE_GAP, GAP), (0.8, SMALL, 1000 * G, AIR)):
        c.segment(f(a, y), f(b, y), color=colour, width=1.6)
        for v in (a, b):
            c.segment(f(v, y - 0.18), f(v, y + 0.18), color=colour, width=1.0)
        c.point(f(m, y), color=colour, r=2.0)
    c.text(f(LARGE[0] - 0.2, 2.1), "air against compounds", pos="left", color=GAP)
    c.text(f(0.4, 0.8), "air against the air of 1892", pos="right", color=AIR)
