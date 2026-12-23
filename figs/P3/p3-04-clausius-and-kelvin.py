"""P3, Chapter 4, fig:one-clausius-and-kelvin. The two forbidden machines, and beside each the usual one."""

from _p3_04 import BIG, bath, cross, machine, page, say, tick
from _p3_border import balance

from chb.figlib import FULL, figure

H = 2.75
PANELS = (("(a)", {"qc": 70, "qh": -70}, False), ("(b)", {"qc": 70, "qh": -100, "w": 30}, True), ("(c)", {"qh": 100, "w": -100}, False), ("(d)", {"qh": 100, "qc": -70, "w": -30}, True))
for _, crossed, _ in PANELS:
    balance(crossed.values(), 0)


@figure("p3-04-clausius-and-kelvin", size=(FULL, H), kind="drawing",
        alt="Four machines between a hot bath above and a cold bath below. (a) with a cross: 70 joules of heat go from the cold bath to the hot one and nothing "
            "else. (b) with a tick: 70 joules leave the cold bath, 30 joules of work enter, 100 joules go to the hot bath. (c) with a cross: 100 joules from the "
            "hot bath become 100 joules of work. (d) with a tick: of 100 joules 30 become work and 70 go to the cold bath.")
def clausius_and_kelvin(c):
    page(c, FULL, H)
    step, w = 3.42, 3.1
    for k, (name, crossed, fine) in enumerate(PANELS):
        x = k * step
        bath(c, x + 0.02, x + w, 5.75, "hot", True)
        bath(c, x + 0.02, x + w, 1.55, "cold", False)
        machine(c, x + 1.35, 3.65, 5.44, 1.86, **crossed, r=0.42, reach=1.0, broad=0.24, names=["$" + str(abs(crossed.get(q, 0))) + "$ J" for q in ("qh", "qc", "w")])
        say(c, x + 0.1, 6.5, name, pos="right")
        (tick if fine else cross)(c, x + 1.35, 0.75)
        say(c, x + 1.35, 0.35, ("a fridge" if k == 1 else "an engine") if fine else "forbidden", "mutedtext", "below", gap=1)
    assert 3 * step + w < BIG + 0.01
