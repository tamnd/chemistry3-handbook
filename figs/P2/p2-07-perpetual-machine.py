"""P2, Chapter 7, fig:cat-perpetual-machine. What would follow if a catalyst could move an equilibrium."""

from _p2_07 import MARK, RED

from chb.figlib import BACK, FULL, figure, tint

GAS = 7                                                # small discs of gas when the catalyst is out
PLACES = ((0.5, 0.5), (1.5, 0.75), (2.4, 0.45), (0.65, 1.55), (1.75, 1.75), (2.5, 1.4), (1.2, 2.35), (2.2, 2.5), (0.5, 2.65))


def cylinder(c, x, high, dip):
    """A cylinder with a piston at the height `high`. With `dip` the catalyst, a green rod, is in the gas."""
    c.path([(x, 0), (x + 3, 0), (x + 3, high), (x, high)], closed=True, color=None, fill=tint("muted", 0.88), layer=BACK)
    c.path([(x, 4.2), (x, 0), (x + 3, 0), (x + 3, 4.2)], width=1.1)
    c.path([(x, high), (x + 3, high), (x + 3, high + 0.3), (x, high + 0.3)], closed=True, width=0.8, fill=tint("ink", 0.6))
    c.segment((x + 1.5, high + 0.3), (x + 1.5, 4.9), width=2.0)
    n = 5 if dip else 9
    for i in range(n):
        px, py = PLACES[i]
        pair = dip and i < 4
        for d in ((-0.13, 0.13) if pair else (0,)):
            c.circle((x + px + d, py), 0.14, color="ink", width=0.5, fill="white")
    y = 1.05 if dip else 5.3
    if dip:
        c.path([(x + 2.55, y), (x + 3.6, y)], color=MARK, width=3.2)
    else:
        c.path([(x + 3.25, 1.05), (x + 4.3, 1.05)], color=MARK, width=3.2)


@figure("p2-07-perpetual-machine", size=(FULL, 2.6), kind="drawing",
        alt="Two cylinders with a piston and arrows from one to the other and back. On the left the catalyst is out of the gas, "
            "there are nine single particles, and the piston is high. On the right the catalyst is in the gas, most particles "
            "are in pairs, and the piston is low. The arrows make a circle that is struck out.")
def perpetual_machine(c):
    cylinder(c, 0, 3.2, False)
    cylinder(c, 8.6, 1.9, True)
    c.text((1.5, -0.5), "catalyst out: piston up")
    c.text((10.1, -0.5), "catalyst in: piston down")
    c.arrow((5.0, 2.9), (8.0, 2.9), width=1.0)
    c.arrow((8.0, 1.9), (5.0, 1.9), width=1.0)
    c.text((6.5, 2.9), "push it in", pos="above", gap=3)
    c.text((6.5, 1.9), "pull it out", pos="below", gap=3)
    c.path([(5.2, 1.5), (7.8, 3.3)], color=RED, width=1.6)
    c.path([(5.2, 3.3), (7.8, 1.5)], color=RED, width=1.6)
