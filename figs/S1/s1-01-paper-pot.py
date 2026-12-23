"""S1, Chapter 1, fig:cho-paper-pot. Hot tea in the paper pot: wet places, then a hole."""

from _s1 import Art, page, pot, puddle, shadow, soft, strip
from _s1_01 import TEA, TEA_EDGE, TOP, look_on, pour

from chb.figlib import FULL, figure

COLOURS = "real"
SPOTS = [((-0.55, 0.45), 0.5), ((0.7, 0.4), 0.42), ((0.15, 0.8), 0.32)]


@figure("s1-01-paper-pot", size=(FULL, 2.3), kind="story",
        alt="Three pictures. One: hot tea runs from a steel pot into the white paper pot. Two: the paper has dark wet places. Teddy opens his mouth. Three: the paper pot has a "
            "hole near its foot, and the tea runs out over the table. Teddy is sad.")
def paper_pot(c):
    page(c, FULL, 2.3)

    def bear(k, b):
        if k:
            look_on(c, (b[0] + b[2]) / 2 + 0.2, 1.1, "o" if k == 1 else "sad", 0.62)

    for n, (x0, _, x1, _) in enumerate(strip(c, 3, FULL, 2.3, top=TOP, behind=bear)):
        a = Art(c, ((x0 + x1) / 2 - (0.4 if n == 0 else 0.0), 0.62), 0.68)
        if n < 2:
            shadow(a, 1.9, 0.03)
            pot(a, "paper", lid=n > 0, spots=SPOTS if n else ())
            if n == 0:
                pour(a, (x1 - a.at[0]) / a.s)
        else:
            puddle(a.sub((0.5, 0)), 2.1, TEA, TEA_EDGE, y=-0.1)
            pot(a.sub(warp=soft(0.25)), "paper", spots=[(p, 1.3 * r) for p, r in SPOTS], hole=True)
