"""E1, Chapter 12, fig:pil-wall-of-fat. The skin of a cell: a molecule with no charge passes the oily middle, a charged one is held by water."""

from _e1 import page, sign
from _e1_12 import ACTIVE, WATER, polar, tint, words
from _e1_tails import layer

from chb.figlib import BACK, FULL, figure
from chb.figlib import elements as el


def h2o(c, p, turn):
    """A molecule of water with its oxygen at p; turn is the direction between the two hydrogen atoms."""
    for s in (1, -1):
        el.atom(c, polar(p, turn + 52 * s, 0.17), "H", r=0.08, show="none")
    el.atom(c, p, "O", r=0.13, show="none")


@figure("e1-12-through-a-wall-of-fat", size=(FULL, 2.7), kind="particles",
        alt="A double layer of molecules lies between two waters, heads outside and tails inside. On the left a dark ball with a white hydrogen, with no charge, goes through from above to "
            "below. On the right a dark ball with a minus sign is surrounded by six molecules of water, and its arrow turns back at the layer.")
def wall(c):
    page(c, FULL, 2.7)
    c.path([(0, 0), (13.46, 0), (13.46, 6.86), (0, 6.86)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.path([(0, 1.95), (13.46, 1.95), (13.46, 4.25), (0, 4.25)], closed=True, color=None, fill="white", layer=BACK)
    layer(c, 0.1, 3.58, 3.1, 8, charge=0, length=0.95)
    layer(c, 4.42, 13.36, 3.1, 20, charge=0, length=0.95)
    x = 4.0
    for y in (5.55, 0.75):
        c.circle((x, y), 0.27, color="ink", width=0.8, fill=ACTIVE)
        el.atom(c, (x + 0.33, y + 0.12), "H", r=0.15, show="none")
    c.arrow((x, 5.1), (x, 1.25), color=ACTIVE, width=1.6)
    words(c, 4.6, 5.75, "with its hydrogen ion:", pos="right")
    words(c, 4.6, 5.33, "no charge, it passes", pos="right")
    p = (10.0, 5.45)
    c.circle(p, 0.27, color="ink", width=0.8, fill=ACTIVE)
    sign(c, p, 0.14, -1)
    for k in range(6):
        a = 60 * k + 15
        h2o(c, polar(p, a, 0.62), a + 180)
    c.path([(10.55, 4.95), (10.85, 4.5), (11.2, 4.5), (11.45, 4.95)], color=ACTIVE, width=1.6, arrow="->", smooth=True)
    words(c, 11.0, 5.95, "charged:", pos="right")
    words(c, 11.0, 5.5, "water holds it", pos="right")
    words(c, 0.15, 6.5, "outside the cell", pos="right", color="mutedtext")
    words(c, 0.15, 0.35, "inside the cell", pos="right", color="mutedtext")
    c.text((9.0, 3.1), "oily middle", pos="center", halo=True)
