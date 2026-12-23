"""S14, Chapter 9, fig:gec-chains-climb. The boiling points of the straight chains with one to ten carbon atoms."""

from _s14 import MARK, page
from _s14_09 import celsius, deg

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

TEN = ("methane", "ethane", "propane", "butane", "pentane", "hexane", "heptane", "octane", "nonane", "decane")
STEPS = [celsius(b) - celsius(a) for a, b in zip(TEN, TEN[1:], strict=False)]
assert all(s > t for s, t in zip(STEPS, STEPS[1:], strict=False)) and min(STEPS) > 0
assert [celsius(n) < 20 for n in TEN] == [True] * 4 + [False] * 6


@figure("s14-09-chains-climb", size=(FULL, 2.9), kind="graph",
        alt="A graph of the boiling point against the number of carbon atoms, 1 to 10. The points climb from -161 °C for methane over -89, -42, 0, 36, 69, 98, 126 and 151 "
            "to 174 °C for decane. A dashed line at 20 °C, a room, has the first four points below it and six above it.")
def chains(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0.4, 10.6), (-200, 220), box=(1.7, 1.25, 13.0, 7.0))
    c.polygon([f(0.4, -200), f(10.6, -200), f(10.6, 20), f(0.4, 20)], fill=tint("#B45309", 0.93), color=None, layer=0)
    for t in range(-200, 201, 100):
        c.segment(f(0.4, t), f(10.6, t), color="light", width=0.6)
        c.text(f(0.4, t), deg(t), pos="left", size="small")
    c.segment(f(0.4, -200), f(10.6, -200), width=0.9)
    c.segment(f(0.4, 20), f(10.6, 20), width=1.3, dash="dashed")
    c.text(f(10.6, -22), "gas in a room of 20 °C", pos="left", gap=2, size="small")
    c.text(f(0.55, 48), "liquid in a room of 20 °C", pos="right", gap=0, size="small")
    at = [f(k + 1, celsius(n)) for k, n in enumerate(TEN)]
    c.path(at, color=MARK, width=1.0, smooth=True)
    for k, (n, p) in enumerate(zip(TEN, at, strict=True)):
        c.circle(p, 0.1, color=MARK, fill=MARK, width=0.4)
        low = k < 4
        c.text((p[0] + (0.2 if low else 0), p[1] + (-0.18 if low else 0.36)), deg(celsius(n), False), pos="right" if low else "center", gap=0, size="small", color=MARK)
        c.text((p[0], 0.9), str(k + 1), size="small")
    c.text((7.35, 0.35), "carbon atoms in the chain", size="small")
