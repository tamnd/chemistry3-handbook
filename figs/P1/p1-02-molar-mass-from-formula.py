"""P1, Chapter 2, fig:mol-molar-mass-from-formula. Glucose taken apart into its atoms and into the masses that they
bring to one mole."""

from _p1_02 import ATOM, FACE

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

COUNT = {"C": 6, "H": 12, "O": 6}
BRINGS = {e: n * ATOM[e] for e, n in COUNT.items()}
assert f"{sum(BRINGS.values()):.3f}" == "180.156"
LONG = 13.0                                       # cm, the length of the whole bar


@figure("p1-02-molar-mass-from-formula", size=(FULL, 2.3), kind="drawing",
        alt="Above, the atoms of one molecule of glucose: 6 carbon, 12 hydrogen, 6 oxygen. Below, a bar for the mass of "
            "one mole, 180.156 g, in three parts: carbon 72.066 g, hydrogen 12.096 g, oxygen 95.994 g.")
def taken_apart(c):
    x = 0.0
    for e, n in COUNT.items():
        w = LONG * BRINGS[e] / sum(BRINGS.values())
        c.rounded_rect(x, 0, x + w, 0.8, 0.02, fill=FACE[e], width=0.8)
        c.text((x + w / 2, -0.4), f"{BRINGS[e]:.3f} g")
        r, columns, step = (0.18, 2, 0.42) if e == "H" else (0.34, 3, 0.95)
        rows = n // columns
        for k in range(n):
            el.atom(c, (x + w / 2 + step * (k % columns - (columns - 1) / 2), 1.35 + r + step * (k // columns)), e, r=r,
                    show="mark" if e == "H" else "symbol")
        c.text((x + w / 2, 1.35 + 2 * r + step * (rows - 1) + 0.4), f"{n} {e}")
        x += w
    c.brace((LONG, -0.75), (0, -0.75), "180.156 g", math=False)
