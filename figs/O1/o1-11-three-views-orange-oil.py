"""O1, Chapter 11, fig:cjg-three-views. The orange oil in three views: the glass, the molecules, and the formula of beta-carotene."""

from _o1_11 import OILY, bones, glass, mol, words

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LONG = "#C2540A"


def fat(c, x, y, s=1.0):
    """A molecule of oil as a sign: three chains on one short back."""
    c.segment((x, y - 0.5 * s), (x, y + 0.5 * s), color="#8A7B3C", width=1.6)
    for k in (-1, 0, 1):
        yy = y + 0.5 * k * s
        c.path([(x + 0.32 * j, yy + (0.09 if j % 2 else -0.09)) for j in range(9)], color="#B9A654", width=1.3)


def rod(c, x, y, slope=0.0, n=11):
    """A molecule of beta-carotene as a sign: a long flat body with two broad ends."""
    a, b = (x, y), (x + 5.4, y + slope)
    c.segment(a, b, color=LONG, width=3.4)
    for p in (a, b):
        c.circle(p, 0.36, fill=LONG, color=None)


@figure("o1-11-three-views-orange-oil", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of the orange oil. What you see: a glass with orange oil. What the particles do: two long flat orange bodies lie "
            "among pale molecules of oil with three chains each. What the symbols say: the skeleton of beta-carotene, a long zigzag "
            "with eleven double bonds and a ring at each end, C40H56.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    glass(see, 5.0, 2.6, 4.6, 5.8, OILY, shreds=0)
    see.text((5.0, 1.3), "orange, and clear")
    for x, y in ((0.7, 7.6), (4.0, 8.0), (7.0, 7.3), (0.5, 4.7), (3.7, 4.55), (7.1, 4.75), (1.4, 1.5), (5.0, 1.45)):
        fat(do, x, y)
    rod(do, 1.7, 6.3, 0.15)
    rod(do, 2.6, 2.9, 0.35)
    m = mol("beta-carotene")
    assert m.counts == {"C": 40, "H": 56} and sum(b.order == 2 for b in m.bonds) == 11
    bones(symbols, m, (5.0, 6.0), 9.4 / (max(p[0] for p in m.xy) - min(p[0] for p in m.xy)))
    symbols.label((5, 3.2), r"\mathrm{C_{40}H_{56}}", pos="center")
    words(symbols, 5, 1.6, "11 double bonds in a row")
