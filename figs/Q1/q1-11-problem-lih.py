"""Q1, Chapter 11, fig:pic-problem-lih. Two neutral atoms and two ions of lithium and hydrogen, the ions as points of charge."""

from _q1_11 import FIRST, GREY, NARROW, SECOND, figure, frame, level_axis, line, page, text, upright

H = 2.9
STEP = 5.39 - 0.75
CROSS = 14.40 / STEP
assert round(STEP, 2) == 4.64 and round(CROSS, 2) == 3.10


@figure("q1-11-problem-lih", size=(NARROW, H), kind="graph",
        alt="Energy in electronvolts against the distance of lithium and hydrogen from 2 to 12 angstrom. The neutral atoms are a flat line at zero. The two ions are a curve that lies at minus 2.6 at 2 angstrom, crosses the flat line between 3 and 3.5 angstrom and rises slowly towards a dashed line at 4.64.")
def lih(c):
    page(c, NARROW, H)
    f = frame(c, (1, 12), (-3, 5.5), (1.2, 1.1, 12.0, 6.4))
    upright(c, f, range(-3, 6), name="E")
    level_axis(c, f, range(1, 11), unit="\\text{\\AA}")
    c.segment(f(2, 0), f(12, 0), color=SECOND, width=2.0)
    c.segment(f(1, STEP), f(12, STEP), color=GREY, width=0.8, dash="dashed")
    line(c, f, lambda r: STEP - 14.40 / r, 2, 12, FIRST, 2.0, "dashed", 160)
    text(c, *f(9.6, 0), r"two neutral atoms, $\mathrm{Li} + \mathrm{H}$", SECOND, "below", gap=5, size="small")
    text(c, *f(6.2, 1.9), r"two ions, $\mathrm{Li}^+$ and $\mathrm{H}^-$", FIRST, "below right", gap=5, size="small")
    text(c, *f(1.2, STEP), "two ions far apart", "#4B5563", "above right", gap=3)
