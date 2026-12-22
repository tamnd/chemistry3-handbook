"""P1, Chapter 12, fig:mag-why-oxygen-is-blue. One packet of light and two molecules of oxygen."""

from _p1_12 import OXYGEN, UP, level

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
STEP = 7918.1 * 1.239841984e-4            # eV: the two single electrons with opposite spins, against the ground state
assert round(STEP, 2) == 0.98 and round(2 * STEP, 2) == 1.96


@figure("p1-12-why-oxygen-is-blue", size=(FULL, 2.1), kind="energy-profile",
        alt="On the left two oxygen molecules side by side, each on its lowest level with two arrows up. An orange packet of "
            "light with 1.98 electronvolts arrives. On the right both molecules are on a level 0.98 electronvolts higher, "
            "and in each of them the two arrows now point in opposite directions.")
def blue(c):
    c.fixed = 1.0
    for x0, y, words in ((0, 0, "before"), (8.2, 1.9, "after")):
        for k in (0, 1):
            x = x0 + 2.1 * k
            c.rounded_rect(x - 0.9, y + 0.12, x + 0.9, y + 0.98, 0.42, fill=OXYGEN, color=None, layer=-5)
            for s in (-1, 1):
                level(c, x + s * 0.4, y + 0.28, 0.27, UP, "u" if (s < 0 or x0 == 0) else "d", 0.46)
        for h in (0, 1.9):
            c.segment((x0 - 1.1, h), (x0 + 3.2, h), color="ink" if h == y else "muted", width=1.4 if h == y else 0.6,
                      dash=None if h == y else "dashed")
        c.text((x0 + 1.05, -0.05), words, pos="below", gap=4)
    pts = [(3.6 + 0.02 * i, 1.35 + 0.16 * __import__("math").sin(0.314 * i)) for i in range(101)]
    c.path(pts, color="#E8590C", width=1.4)
    c.arrow((5.6, 1.35), (5.95, 1.35), color="#E8590C", width=1.4)
    c.label((4.75, 1.6), r"1.98\ \mathrm{eV}", pos="above", gap=3)
    c.arrow((6.55, 0.05), (6.55, 1.85), color="ink", width=0.9)
    c.label((6.55, 0.55), r"0.98\ \mathrm{eV}", pos="left", gap=3)
    c.text((6.45, 0.12), "for each", pos="left", gap=1)
