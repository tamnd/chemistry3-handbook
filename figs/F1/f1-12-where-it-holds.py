"""F1, Chapter 12, fig:apx-where-it-holds. Where the short formula for a weak acid is right within 1 and 5 percent."""

import math

from _f1_12 import EXACT, SHORT
from _f1_12c import AMMONIUM, ETHANOIC, FLUORIC, full, short

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

LOW, HIGH = 2.0, 12.0


def error(pk, lc):
    ka, c = 10 ** -pk, 10 ** lc
    return short(ka, c) / full(ka, c) - 1


def edge(lc, level):
    """The pKa where the error has the value level: it falls when the acid gets weaker."""
    a, b = -2.0, 16.0
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if error(m, lc) > level else (a, m)
    return min(max((a + b) / 2, LOW), HIGH)


ROWS = [-7 + 0.1 * n for n in range(71)]


@figure("f1-12-where-it-holds", size=(FULL, 3.1), kind="graph",
        alt="A map with the p K a from 2 to 12 to the right and the concentration from 10 to the minus 7 to 1 upwards. A wedge of good values fills the upper "
            "middle. Its left border climbs to the upper left, and its right border climbs to the upper right. Left of it too much acid has split and the "
            "formula is too high. Below it on the right the water counts, and the formula is too low. Three acids stand as dots at 0.001 mol per litre.")
def where_it_holds(c):
    f = ph.Frame(c, (LOW, HIGH), (-7, 0), box=(0, 0, 16.6, 9.6))
    c.polygon([f(LOW, -7), f(HIGH, -7), f(HIGH, 0), f(LOW, 0)], fill=tint(SHORT, 0.88), color=None)
    for level, k in ((0.05, 0.82), (0.01, 0.62)):
        left, right = [f(edge(y, level), y) for y in ROWS], [f(edge(y, -level), y) for y in ROWS]
        c.polygon([*left, *right[::-1]], fill=tint(EXACT, k), color=None)
        c.polyline(left, color=EXACT, width=0.9)
        c.polyline(right, color=EXACT, width=0.9)
    f.axes(r"\mathrm{p}K_\mathrm{a}", "", "", "", xticks=(2, 4, 6, 8, 10, 12), yticks=(-6, -4, -2, 0), grid=False, over=0.3,
           yticklabels=("10^{-6}", "10^{-4}", "10^{-2}", "1"))
    c.text((0.3, 10.2), "concentration, mol/L", pos="right", gap=0)
    for pk, name, where in ((FLUORIC, r"\mathrm{HF}", "above"), (ETHANOIC, r"\mathrm{CH_3COOH}", "below"), (AMMONIUM, r"\mathrm{NH_4^+}", "above left")):
        c.points([f(pk, -3)], color="ink", r=3.0)
        c.label(f(4.4 if pk == ETHANOIC else pk, -3), name, pos=where, gap=5)
    c.text(f(7.3, -1.2), "within 1 percent", pos="center")
    c.text(f(2.3, -5.0), "too much is split:", pos="right", gap=0, color=SHORT)
    c.text(f(2.3, -5.7), "too high", pos="right", gap=0, color=SHORT)
    c.text(f(11.8, -5.0), "the water counts:", pos="left", gap=0, color=SHORT)
    c.text(f(11.8, -5.7), "too low", pos="left", gap=0, color=SHORT)
    c.text((17.0, 6.4), "pale green:", pos="right", gap=0, color=EXACT)
    c.text((17.0, 5.6), "within 5 percent", pos="right", gap=0, color=EXACT)


assert math.isclose(edge(-2, 0.01), 2 + math.log10(0.9803 / 0.0197 ** 2), abs_tol=0.01)      # the left border is c/K = (1 - f)/f^2
assert all(error(FLUORIC, -3) > 0.4 and 0.05 < error(ETHANOIC, -3) < 0.07 and -0.01 < error(AMMONIUM, -3) < 0 for _ in (1,))
