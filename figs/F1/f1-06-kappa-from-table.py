"""F1, Chapter 6, fig:var-kappa-from-table. The compressibility of water at 25 °C from ten steps of a table, and the line beyond it."""

from _f1_06 import HOLD_T, TILE
from _f1_06e import FALL, K0, KAPPAS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-06-kappa-from-table", size=(WIDE, 2.55), kind="graph",
        alt="The compressibility of water in millionths per bar against the pressure from 0 to 400 bar. Ten points fall evenly from 45.2 at "
            "6 bar to 44.1 at 96 bar. A dashed straight line goes on from them and is at 43.0 at 190 bar, where a ring marks it.")
def kappa_from_table(c):
    f = ph.Frame(c, (0, 400), (40, 46), box=(0, 0, 11.4, 4.9))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400), yticks=(40, 41, 42, 43, 44, 45, 46))
    line = lambda q: 1e6 * (K0 - FALL * (q - 6))
    c.segment(f(0, line(0)), f(390, line(390)), color=TILE, width=1.3, dash="dashed")
    for q, k in KAPPAS.items():
        assert abs(1e6 * k - line(q)) < 0.06
        f.point(q, 1e6 * k, color=HOLD_T, r=2.2)
    c.circle(f(190, line(190)), 0.1, fill="white", color=TILE, width=1.3)
    c.text(f(190, line(190)), "43.0 at 190 bar", pos="above right", color=TILE, halo=True)
    c.text(f(40, 44.95), "from the table", pos="above right", color=HOLD_T, halo=True, gap=6)
    c.text((0.1, 5.5), "compressibility ($10^{-6}$/bar)", pos="right", gap=0)
    c.text((11.4, -1.15), "pressure (bar)", pos="left", gap=0)
