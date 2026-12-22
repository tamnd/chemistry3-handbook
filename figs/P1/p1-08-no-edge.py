"""P1, Chapter 8, fig:pul-no-edge. The density of the cloud of H and Na on a log axis, and three places to stop."""

import math

from _p1_08 import A0, LEFT, PUSH

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CUBE = (100 / A0) ** 3                  # cubic bohr in a cube with an edge of 100 pm


def orbital(n, zeta, r):
    """The density of one electron, averaged over all directions, of a cloud r^(n-1) exp(-zeta r); r in bohr."""
    return (2 * zeta) ** (2 * n + 1) / math.factorial(2 * n) * r ** (2 * n - 2) * math.exp(-2 * zeta * r) / (4 * math.pi)


def density(shells, pm):
    """Electrons in a cube with an edge of 100 pm. shells: (electrons, n, charge that is left by the rules of Slater)."""
    return CUBE * sum(q * orbital(n, z / n, pm / A0) for q, n, z in shells)


H = [(1, 1, 1.0)]
NA = [(2, 1, 10.7), (8, 2, 6.85), (1, 3, 2.2)]


def edge(shells, limit):
    lo, hi = 20.0, 900.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if density(shells, mid) > limit else (lo, mid)
    return lo


LIMIT = 0.001 * CUBE                    # the limit of Rahm and co-authors, 0.001 electrons in a cubic bohr
assert round(LIMIT, 4) == 0.0067 and round(edge(H, LIMIT)) == 152 and round(edge(H, LIMIT / 10)) == 213
assert abs(edge(H, LIMIT) - A0 * math.log(1000 / math.pi) / 2) < 1e-6
assert round(edge(NA, LIMIT), -1) == 230


@figure("p1-08-no-edge", size=(FULL, 3.0), kind="graph",
        alt="The density of the cloud of a hydrogen atom and of a sodium atom against the distance from the nucleus, on a "
            "log axis from 100 down to 0.0001 electrons in a cube of 100 picometres. Hydrogen falls as a straight line. "
            "Sodium falls steeply, then has a shoulder from the outer electron. Neither becomes zero. A line at 0.0067 "
            "cuts hydrogen at 152 and sodium at about 230 picometres. A line ten times lower cuts hydrogen at 213.")
def no_edge(c):
    f = ph.Frame(c, (0, 420), (-4, 3), box=(0, 0, 9.6, 5.2))
    f.axes("r", r"\text{density}", "pm", "", xticks=range(0, 401, 100), yticks=range(-4, 4), grid=False,
           yticklabels=["10^{-4}", "10^{-3}", "0.01", "0.1", "1", "10", "100", "1000"])
    xs = [*range(4, 40), *range(40, 413, 4)]
    hx = [x for x in (1e-6, *xs) if density(H, x) > 1e-4]
    f.curve((hx, [math.log10(density(H, x)) for x in hx]), color=LEFT, width=1.3)
    nx = [x for x in xs if density(NA, x) < 1000]
    f.curve((nx, [math.log10(density(NA, x)) for x in nx]), color=PUSH, width=1.3)
    for limit, places in ((LIMIT, ((H, LEFT), (NA, PUSH))), (LIMIT / 10, ((H, LEFT),))):
        y = math.log10(limit)
        c.path([f(0, y), f(420, y)], color="muted", width=0.6, dash="dashed")
        for shells, colour in places:
            r = edge(shells, limit)
            c.path([f(r, y), f(r, -4)], color=colour, width=0.6, dash="dashed")
            c.point(f(r, y), color=colour, r=2.2)
    c.text(f(300, -1.95), "sodium", pos="center", color=PUSH)
    c.text(f(38, -1.45), "hydrogen", pos="center", color=LEFT)
    c.text(f(425, math.log10(LIMIT)), "stop here", pos="right")
    c.text(f(425, math.log10(LIMIT / 10)), "or here?", pos="right")
