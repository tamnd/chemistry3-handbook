"""T6, Chapter 7, section 2. From the measured colour to E(t): divide by the area."""

from _t6 import REAL, page, plot, ring, says, tint, words
from _t6_07 import AREA, BACK, E_PULSE, FULL, SALT, TIME, figure

H = 2.95


@figure("t6-07-colour-to-e", size=(FULL, H), kind="graph",
        alt="Two graphs of the same shape. Left: grams in a litre at the outlet against the time in minutes, 0, 6, 10, 8, 6, 4, 3, 2, 1, 0, with an area of 40 gram minutes in a litre. Right: every value divided by 40, with the top at 0.25 for each minute and an area of one.")
def way(c):
    page(c, FULL, H)
    for x, ys, top, ticks, label, word in ((1.3, SALT, 11, (0, 5, 10), "$c$ in g/L", "area 40"), (8.3, E_PULSE, 0.275, (0, 0.1, 0.2), r"$E(t)$ in $\mathrm{min^{-1}}$", "area 1")):
        at = plot(c, (x, 1.4, x + 4.5, 5.9), (0, 9.4), (0, top), (0, 3, 6, 9), ticks, "minutes", label)
        c.path([at(t, y) for t, y in zip(TIME, ys, strict=True)], closed=True, color=None, width=0, fill=tint(REAL, 0.8), layer=BACK)
        c.path([at(t, y) for t, y in zip(TIME, ys, strict=True)], color=REAL, width=1.8)
        for t, y in zip(TIME, ys, strict=True):
            ring(c, *at(t, y))
        words(c, *at(3.6, 0.24 * top), word)
    c.arrow((6.3, 3.9), (7.4, 3.9), width=1.8)
    words(c, 6.85, 4.3, rf"$\div {AREA:.0f}$")
    says(c, 13.3, 0.3, "invented")
