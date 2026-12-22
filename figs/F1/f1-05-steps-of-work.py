"""F1, Chapter 5, fig:are-steps-of-work. The work of one, two and ten steps as strips under the pressure of the gas."""

from _f1_05 import AREA, CURVE, isotherm, steps_of_work

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-steps-of-work", size=(FULL, 2.3), kind="graph",
        alt="Three times the falling pressure of a gas between 10 and 20 litres, with strips below the curve. One strip has 1239 "
            "joules, two strips have 1446 and ten have 1658. The more strips, the less room is left between them and the curve.")
def the_steps_of_work(c):
    for i, (n, words) in enumerate(((1, "1239 J"), (2, "1446 J"), (10, "1658 J"))):
        assert f"{steps_of_work(n):.0f} J" == words
        f = ph.Frame(c, (0, 23), (0, 2.8), box=(5.35 * i, 0, 5.35 * i + 4.7, 4.3))
        w = 10 / n
        for j in range(n):
            a, b = 10 + j * w, 10 + (j + 1) * w
            c.polygon([f(a, 0), f(b, 0), f(b, isotherm(b)), f(a, isotherm(b))], fill=tint(AREA, 0.55), color=AREA, width=0.6)
        f.axes("", "", "", "", xticks=(0, 10, 20), yticks=(0, 1, 2), yticklabels=("0", "1", "2") if i == 0 else [""] * 3, over=0.25)
        c.curve([f(9 + 0.1 * k, isotherm(9 + 0.1 * k)) for k in range(131)], color=CURVE, width=1.5)
        for v in (10, 20):
            c.point(f(v, isotherm(v)), color=CURVE, r=2.2)
        c.text((5.35 * i + 4.5, 3.95), "one step" if n == 1 else f"{'two' if n == 2 else 'ten'} steps", pos="left", gap=0)
        c.text(f(5, 0.42), words, pos="center", color=AREA)
    c.text((0.1, 4.85), "pressure (bar)", pos="right", gap=0)
    c.text((15.4, -1.1), "volume (L)", pos="left", gap=0)
