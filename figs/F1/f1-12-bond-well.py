"""F1, Chapter 12, fig:apx-bond-well. The bond curve of hydrogen and the parabola at its lowest point. Data: data/P1/pachucki-2010."""

from _f1_12 import EXACT, SHORT
from _f1_12b import DEPTH, FLOOR, NEWTON, STIFF, bond, parabola

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert (round(STIFF, 3), round(NEWTON)) == (0.347, 576) and round(9.81 / NEWTON * 1000) == 17
assert [round(bond(FLOOR + x), 1) for x in (-10, -5, 5, 10)] == [21.8, 4.8, 3.9, 14.1] and round(bond(FLOOR + 40)) == 132
assert [round(parabola(FLOOR + x), 1) for x in (5, 10)] == [4.3, 17.3] and round(parabola(FLOOR + 40)) == 277
assert [round(100 * (parabola(FLOOR + x) / bond(FLOOR + x) - 1)) for x in (-10, -5, 5, 10)] == [-20, -11, 11, 23]
REST = 26                      # kJ/mol, the lowest energy of the molecule above the floor (P1, Section 9.1)


def edge(f, a, b):
    """Where f reaches REST between a (below it) and b (above it)."""
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < REST else (a, m)
    return a


ENDS = [edge(f, FLOOR, FLOOR + s * 25) - FLOOR for f in (bond, parabola) for s in (-1, 1)]
assert [round(x) for x in ENDS] == [-11, 14, -12, 12] and round(parabola(FLOOR + ENDS[1]) / REST, 2) == 1.33


@figure("f1-12-bond-well", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the energy against the distance of two hydrogen atoms. In the first, the bond curve has a valley at 74 pm and flattens out "
            "at 458 to the right, and the parabola goes up steeply on both sides. In the second, from 58 to 94 pm, the two run together near the "
            "lowest point. On the right the parabola is above the curve, on the left below. A grey line at 26 crosses both.")
def bond_well(c):
    f = ph.Frame(c, (30, 300), (0, 500), box=(0, 0, 9.3, 8.4))
    f.axes("d", "", r"\mathrm{pm}", "", xticks=(50, 100, 150, 200, 250), yticks=(0, 100, 200, 300, 400, 500), over=0.3)
    span = (2 * 500 / STIFF) ** 0.5
    c.segment(f(30, DEPTH), f(300, DEPTH), color="muted", width=0.9, dash="dashed")
    c.curve(f.fn(parabola, FLOOR - min(span, 44), FLOOR + span), color=SHORT, width=1.4)
    c.curve(f.fn(bond, 40.6, 300), color=EXACT, width=1.9)
    c.text(f(150, 200), "bond", pos="right", gap=0, color=EXACT)
    c.text(f(118, 40), "spring", pos="right", gap=0, color=SHORT)
    c.segment(f(116, 45), f(94, 60), color=SHORT, width=0.6)
    c.text((0.3, 9.0), "(a) kJ/mol", pos="right", gap=0)
    g = ph.Frame(c, (58, 94), (0, 50), box=(12.5, 0, 21.2, 8.4))
    g.axes("d", "", r"\mathrm{pm}", "", xticks=(60, 70, 80, 90), yticks=(0, 10, 20, 30, 40, 50), over=0.3)
    c.segment(g(58, REST), g(94, REST), color="muted", width=1.3)
    c.curve(g.fn(parabola, 58, FLOOR + (100 / STIFF) ** 0.5), color=SHORT, width=1.5)
    c.curve(g.fn(bond, 59.8, 94), color=EXACT, width=1.9)
    c.points([g(FLOOR, 0)], color="ink", r=2.6)
    c.text((12.8, 9.0), "(b) kJ/mol", pos="right", gap=0)
