"""P6, Chapter 4, fig:mon-who-is-wrong. The gap between the two roads beside what single errors would change."""

from _p6_04 import ENERGY, FULL, GREY, R, SMALL, STORE, hatch, log, page, rect, words

from chb.figlib import figure


@figure("p6-04-who-is-wrong-by-one", size=(FULL, 2.8), kind="graph",
        alt="Horizontal bars in joules per kelvin and mole. The gap 0.89. Under it the changes: the measurements of the "
            "authors, up to about 0.2; the slope of the vapour pressure wrong by 1 percent, 0.94; the heats of the liquid "
            "by 1 percent, 0.27; the mass by 1 percent, 0.12; the heats of the solid by 1 percent, 0.60.")
def f(c):
    page(c, FULL, 2.8)
    gap = 69.9565 - 69.0651
    mass = 1.5 * R * log(1.01)
    assert round(gap, 2) == 0.89 and round(mass, 2) == 0.12
    rows = (("the gap", gap, "0.89", ENERGY), ("their own measurements", 0.05 * 4.184, "up to about 0.2", GREY),
            ("vapour pressure slope, 1 \\%", 0.940956, "0.94", STORE), ("heats of the liquid, 1 \\%", 0.272412, "0.27", STORE),
            ("mass of the atom, 1 \\%", mass, "0.12", STORE), ("heats of the solid, 1 \\%", 0.6, "0.60", STORE))
    x0, k = 5.6, 6.0
    for i, (s, v, shown, color) in enumerate(rows):
        y = 6.35 - 0.98 * i - (0.15 if i else 0)
        words(c, 5.4, y, s, pos="left")
        rect(c, x0, y - 0.28, x0 + k * v, y + 0.28, color=color, fill=color, k=0.6)
        if i == 0:
            hatch(c, x0, y - 0.28, x0 + k * v, y + 0.28, color=color)
        words(c, x0 + k * v + 0.15, y, shown, pos="right", color=color)
    c.segment((x0 + k * gap, 0.75), (x0 + k * gap, 6.0), color=ENERGY, width=0.9, dash="dashed")
    c.segment((x0, 0.75), (x0, 6.75), width=0.9)
    words(c, 8.6, 0.35, "J/(K mol)", size=SMALL, color=GREY)
