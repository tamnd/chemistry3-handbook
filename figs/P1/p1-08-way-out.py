"""P1, Chapter 8, fig:pul-way-out. The charge that pulls on a 2p electron of Na and of Na+ on its way out.

The shells of the other electrons are clouds r^(n-1) exp(-zeta r) with zeta = Z_eff/n from the rules of Slater. At the
distance r only the charge inside the ball of radius r counts.
"""

import math

from _p1_08 import A0, LEFT, PUSH, slater

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def inside(n, z, pm):
    """The part of a cloud r^(n-1) exp(-z r/n) in the ball of radius pm."""
    x = 2 * z / n * pm / A0
    return 1 - math.exp(-x) * sum(x ** k / math.factorial(k) for k in range(2 * n + 1))


Z1, Z2, Z3 = 11 - 0.30, slater(11, 10)[2], slater(11)[2]
assert (round(Z1, 2), round(Z2, 2), round(Z3, 2)) == (10.70, 6.85, 2.20)


def ion(pm):
    return 11 - 2 * inside(1, Z1, pm) - 7 * inside(2, Z2, pm)


def atom(pm):
    return ion(pm) - inside(3, Z3, pm)


assert ion(40) - atom(40) < 0.01                       # deep inside the two are equal
assert abs(ion(900) - 2) < 1e-3 and abs(atom(900) - 1) < 1e-2
# the work against the missing push: 1440 eV pm times the integral of the difference over r squared, from 40 pm
_h = 0.5
EXTRA = sum(1439.96 * inside(3, Z3, r) / r ** 2 * _h for r in (40 + _h * (k + 0.5) for k in range(40000)))
assert 5.5 < EXTRA < 9.3, EXTRA                         # measured: 47.29 - 38.0 = 9.3 eV; the rough clouds give two thirds


@figure("p1-08-way-out", size=(FULL, 2.7), kind="graph",
        alt="The charge that pulls on a 2p electron against its distance from the nucleus, from 0 to 500 picometres. Both "
            "curves start at 11 and fall together to about 2 at 120 picometres. Then the curve of the sodium ion stays at 2, "
            "and the curve of the atom goes down to 1. The gap between them is shaded.")
def way_out(c):
    f = ph.Frame(c, (0, 500), (0, 11.6), box=(0, 0, 10.2, 4.7))
    xs = list(range(80, 501, 6))
    c.polygon([*(f(x, ion(x)) for x in xs), *(f(x, atom(x)) for x in reversed(xs))], fill=tint(LEFT, 0.6), color="none", width=0)
    f.axes("r", r"\text{charge}", "pm", "", xticks=range(0, 501, 100), yticks=[0, 1, 2, 4, 6, 8, 10, 11], grid=False)
    f.curve(ion, 0.01, 500, color=LEFT, width=1.5)
    f.curve(atom, 0.01, 500, color=PUSH, width=1.3, dash="dashed")
    c.label(f(500, 2), r"\mathrm{Na}^{+}", pos="right", color=LEFT, gap=4)
    c.label(f(500, 1), r"\mathrm{Na}", pos="right", color=PUSH, gap=4)
    c.text(f(75, 7.2), "here both feel the same pull", pos="right", gap=2)
    c.text(f(230, 3.6), "here the 3s electron hides one more proton", pos="right", gap=0)
    c.arrow(f(300, 3.2), f(330, 1.65), color="ink", width=0.8)
