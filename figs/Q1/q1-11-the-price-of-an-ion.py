"""Q1, Chapter 11, fig:pic-price-of-an-ion. Two atoms and two ions, far apart and near."""

from _q1_11 import FIRST, GREY, H2, KINETIC, NARROW, SECOND, figure, frame, level_axis, line, page, text, upright

H = 3.0
PRICE = 13.598 - 0.754
ROUGH = (1 - 0.375) * H2.HARTREE
assert (round(PRICE, 2), round(ROUGH, 1), round(14.40 / PRICE, 2)) == (12.84, 17.0, 1.12)


@figure("q1-11-the-price-of-an-ion", size=(NARROW, H), kind="graph",
        alt="Energy in electronvolts against the distance from 0 to 12 angstrom. Two atoms are a flat line at zero. Two ions are a curve that starts below zero at 1 angstrom, crosses the line of the atoms at 1.12 angstrom and rises towards a dashed line at 12.84. A second dashed line at 17.0 is for ions with unchanged clouds.")
def price(c):
    page(c, NARROW, H)
    f = frame(c, (0, 12), (-3, 19), (1.2, 1.1, 12.2, 6.7))
    upright(c, f, (0, 5, 10, 15), name="E")
    level_axis(c, f, range(0, 11, 2), unit=r"\text{\AA}")
    c.segment(f(0, 0), f(12, 0), color=SECOND, width=2.0)
    for v, name in ((PRICE, "ions far apart, measured: 12.84 eV"), (ROUGH, "ions with unchanged clouds: 17.0 eV")):
        c.segment(f(0, v), f(12, v), color=GREY, width=0.9, dash="dashed")
        text(c, *f(4.9, v), name, "#4B5563", "above right", gap=3)
    line(c, f, lambda r: PRICE - 14.40 / r, 0.9, 12, FIRST, 2.0, "dashed", 200)
    text(c, *f(6.6, 8.7), r"$\mathrm{H}^+$ and $\mathrm{H}^-$ pull each other", FIRST, gap=0, size="small", pos="right")
    text(c, *f(7.4, 0), "two atoms", SECOND, "above right", gap=4, size="small")
    c.path([f(2.3, 2.6), f(1.2, 0.2)], color=KINETIC, width=0.6)
    text(c, *f(2.3, 2.6), "level at 1.12 angstrom", KINETIC, "right", gap=3)
