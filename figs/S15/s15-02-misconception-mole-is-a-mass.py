"""S15, Chapter 2, fig:doz-misconception-mole-is-a-mass. Three scales with one mole each."""

from _s15 import MARK, page, pocket_scale
from _s15_02 import STEEL, tumbler

from chb.figlib import FULL, figure, tint

W = 2.54 * FULL / 3
MASS = {"C": 12.01, "H2O": 2 * 1.008 + 16.00, "Fe": 55.85}
assert round(MASS["H2O"], 2) == 18.02


@figure("s15-02-misconception-mole-is-a-mass", size=(FULL, 1.75), kind="drawing",
        alt="Three pocket scales. On the first a small heap of black carbon powder with the display 12.0 g, on the second a glass with a little water and 18.0 g, on the third a "
            "block of iron and 55.8 g. Under each stands: 1 mol, and the name of the thing.")
def scales(c):
    page(c, FULL, 1.75)
    for k, (g, name) in enumerate((("12.0 g", "1 mol of C atoms"), ("18.0 g", "1 mol of H₂O molecules"), ("55.8 g", "1 mol of Fe atoms"))):
        x = (k + 0.5) * W
        y = pocket_scale(c, x, 1.0, g, w=3.1)
        if k == 0:
            c.path([(x - 0.95, y), (x - 0.5, y + 0.45), (x - 0.1, y + 0.72), (x + 0.2, y + 0.68), (x + 0.6, y + 0.36), (x + 0.95, y)], closed=True, width=0.7, fill=tint("ink", 0.25))
        elif k == 1:
            tumbler(c, x, y, 1.2, 1.7, 0.3)
        else:
            c.rounded_rect(x - 0.6, y, x + 0.6, y + 1.2, 0.05, width=0.9, fill=tint(STEEL, 0.45))
        c.text((x, 0.42), name, pos="center", color=MARK)
