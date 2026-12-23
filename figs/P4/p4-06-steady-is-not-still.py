"""P4, Chapter 6, fig:nev-steady-is-not-still. Three levels that stand still, for three different reasons."""

from _p4_06 import BACK, FORMED, FORWARD, FULL, UNDER, USED, WATER, page, tint

from chb.figlib import figure


def tank(c, x, y, w=2.2, h=1.6, level=0.95):
    c.path([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], closed=True, color=None, fill=tint(WATER, 0.75), layer=UNDER)
    c.segment((x, y + level), (x + w, y + level), color=WATER, width=0.8)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], width=1.1)


@figure("p4-06-steady-is-not-still", size=(FULL, 2.3), kind="drawing",
        alt="Three tanks with a level that stands still. Left: a closed tank with water, no flow at all. Middle: a tap runs in and a pipe runs out at "
            "the bottom, water flows through. Right: two tanks side by side, joined by two arrows of the same size in opposite directions, "
            "nothing passes through.")
def still(c):
    page(c, FULL, 2.3)
    for x, a, b, col in ((1.9, "nothing flows", "a store", "ink"), (6.6, "it flows through", "a steady state", FORWARD), (11.4, "as much forth as back", "an equilibrium", BACK)):
        c.text((x, 5.4), b, pos="center", color=col)
        c.text((x, 0.4), a, pos="center")
    tank(c, 0.8, 1.6)
    tank(c, 5.5, 1.6)
    c.path([(4.75, 4.45), (6.6, 4.45), (6.6, 4.0)], width=3.2, color="muted")
    c.path([(6.6, 3.95), (6.6, 2.6)], width=2.2, color=WATER)
    c.arrow((7.75, 1.8), (8.75, 1.8), color=FORMED, width=1.8)
    c.arrow((4.5, 4.05), (5.6, 4.05), color=USED, width=1.8)
    tank(c, 9.7, 1.6, 1.35)
    tank(c, 11.85, 1.6, 1.35)
    c.arrow((10.7, 3.7), (12.2, 3.7), color=USED, width=1.8)
    c.arrow((12.2, 4.2), (10.7, 4.2), color=USED, width=1.8)
