"""P1, Chapter 8, fig:pul-price-to-charge. From the price of the first electron of Na and K to the charge that is left."""

from _p1_08 import FIRST, LEFT, PUSH, RYDBERG, road

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def price(z, n):
    return RYDBERG * z * z / n ** 2


ATOMS = (("Na", 3, LEFT), ("K", 4, PUSH))
for _s, _n, _ in ATOMS:
    assert abs(price(road(_s), _n) - FIRST[_s]) < 1e-9


@figure("p1-08-price-to-charge", size=(WIDE, 2.9), kind="graph",
        alt="The price of an electron against the charge that is left, for the levels n = 3 and n = 4. The curve of n = 4 lies "
            "lower. From 5.14 electronvolts on the upright axis a dashed line meets the curve of n = 3 at the charge 1.84, "
            "sodium. From 4.34 electronvolts a line meets the curve of n = 4 at 2.26, potassium.")
def price_to_charge(c):
    f = ph.Frame(c, (1, 3), (0, 10), box=(0, 0, 8.2, 5.0))
    f.axes(r"Z_\mathrm{eff}", r"\text{price}", "", "eV", xticks=[1, 1.5, 2, 2.5, 3], yticks=range(0, 11, 2), grid=False)
    f.curve(lambda z: price(z, 3), 1, 2.55, color=LEFT, width=1.4)
    f.curve(lambda z: price(z, 4), 1, 3.0, color=PUSH, width=1.4)
    for s, n, colour in ATOMS:
        z, e = road(s), FIRST[s]
        c.path([f(1, e), f(z, e), f(z, 0)], color=colour, width=0.8, dash="dashed")
        c.point(f(z, e), color=colour, r=2.8)
        c.label(f(z, e), rf"\mathrm{{{s}}}", pos="above left" if s == "Na" else "below right", color=colour, gap=3)
        c.label(f(z, 0.45), f"{z:.2f}", pos="right", color=colour, gap=3)
    c.label(f(2.55, price(2.55, 3)), "n = 3", pos="right", color=LEFT, gap=3)
    c.label(f(3, price(3, 4)), "n = 4", pos="right", color=PUSH, gap=3)
