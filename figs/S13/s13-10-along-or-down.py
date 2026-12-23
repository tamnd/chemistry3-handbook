"""S13, Chapter 10, fig:tre-along-or-down. Row 3 along, group 1 down, all atoms to one scale."""

from _s13 import page
from _s13_10 import ALONG, DOWN, RADIUS, disc

from chb.figlib import FULL, figure

K = 0.0062


@figure("s13-10-along-or-down", size=(FULL, 3.3), kind="drawing",
        alt="Discs to one scale. Along a row, sodium, aluminium and chlorine have the radii 166, 121 and 102 picometres: more plus in the nucleus, the same shell, "
            "the same ten electrons between, so the atom is smaller. Down a column, lithium, sodium and potassium have 128, 166 and 203: one shell more each time, "
            "and the plus that comes through stays about plus 1, so the atom is larger.")
def along(c):
    page(c, FULL, 3.3)
    x0, ys = 1.6, (7.1, 4.75, 1.75)
    for s, y in zip(("Li", "Na", "K"), ys, strict=True):
        disc(c, x0, y, RADIUS[s] * K, rf"\mathrm{{{s}}}", f"{RADIUS[s]}")
    for x, s in ((5.4, "Al"), (8.7, "Cl")):
        disc(c, x, ys[1], RADIUS[s] * K, rf"\mathrm{{{s}}}", f"{RADIUS[s]}")
    c.arrow((3.0, ys[1]), (4.3, ys[1]), color=ALONG, width=1.8)
    c.arrow((6.5, ys[1]), (7.8, ys[1]), color=ALONG, width=1.8)
    c.arrow((3.35, 7.1), (3.35, 5.75), color=DOWN, width=1.8)
    c.arrow((3.35, 3.7), (3.35, 1.4), color=DOWN, width=1.8)
    c.text((9.7, 5.2), "along: smaller", pos="right", color=ALONG)
    for i, w in enumerate(("1. more plus", "2. the same shell", "3. ten between")):
        c.text((9.7, 4.7 - 0.5 * i), w, pos="right", size="footnotesize")
    c.text((3.9, 2.9), "down: larger", pos="right", color=DOWN)
    for i, w in enumerate(("1. and 3. grow together, so about +1 comes through", "2. one shell more, so the electron is farther away")):
        c.text((3.9, 2.4 - 0.5 * i), w, pos="right", size="footnotesize")
    c.text((13.3, 7.5), "radii in pm", pos="left", size="footnotesize", color="muted")
