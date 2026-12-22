"""F1, Chapter 9, fig:eig-long-chains. All levels of the chains with 1 to 12 orbitals, and the step from filled to empty."""

from _f1_09 import FIRST, KEEP, SECOND
from _f1_09c import chain, solve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-09-long-chains", size=(FULL, 2.9), kind="graph",
        alt="A graph with the number of orbitals to the right, from 1 to 12, and the energy up. Each chain has as many marks as orbitals, "
            "all between minus 2 and 2. The lower half is filled, and chains with an odd number have a ring at zero. Arrows at 2, 4, 6 and "
            "12 show the step from the highest filled to the lowest empty level, and it gets shorter.")
def long_chains(c):
    f = ph.Frame(c, (0.3, 12.8), (-2.2, 2.2), box=(0, 0, 10.6, 5.2))
    f.axes("", "", xticks=(1, 2, 4, 6, 8, 10, 12), yticks=(-2, -1, 0, 1, 2), over=0.2)
    for n in range(1, 13):
        w = -solve(chain(n))[0]
        for j, e in enumerate(w):
            filled = min(2, max(0, n - 2 * j))
            k = {2: KEEP, 1: KEEP, 0: SECOND}[filled]
            a, b = f(n - 0.28, e), f(n + 0.28, e)
            c.path([a, b], color=k, width=2.6 if filled else 1.2)
            if filled == 1:
                c.circle(f(n, e), 0.1, color=KEEP, fill="white", width=1.2)
        if n in (2, 4, 6, 12):
            lo, up = w[n // 2 - 1], w[n // 2]
            c.arrow(f(n, lo), f(n, up), color=FIRST, width=1.2)
            if n < 12:
                c.text(f(n + 0.1, 0.3), f"{up - lo:.2f}", pos="right", gap=0, color=FIRST)
    c.text((0, 5.75), "energy, in units of |β|", pos="right", gap=0)
    c.text((5.3, -0.95), "orbitals in the chain", pos="center", gap=0)
    c.text((10.8, 4.2), "empty", pos="right", gap=0, color=SECOND)
    c.text((10.8, 0.9), "filled", pos="right", gap=0, color=KEEP)
    c.view(-0.8, 12.2, -1.3, 6.1)
