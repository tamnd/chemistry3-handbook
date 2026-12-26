"""P7, Chapter 6, fig:ent-against-the-tables. The distance from the tables, counted in our own uncertainty."""

from _p7 import STRUT, page
from _p7_06 import CELLS, FOUR, change, graph

from chb.figlib import FULL, MARK, figure, tint

S = CELLS["silver"]
CP = change({"Ag(cr)": 1, "H+(aq)": 1, "Cl-(aq)": 1}, {"H2(g)": 0.5, "AgCl(cr)": 1}, "Cp")
WIDTH = (0.02, 0.5, 0.2, 15)
AWAY = [(ours - theirs) / w for ours, theirs, w in zip(FOUR, (S.g, S.s, S.h, CP), WIDTH, strict=True)]
assert round(CP) == -176 and all(abs(a) <= 1.005 for a in AWAY) and [round(a, 1) for a in AWAY] == [0.0, 1.0, 0.8, 0.9]


@figure("p7-06-against-the-tables", size=(FULL, 2.4), kind="graph",
        alt="Four dots beside a zero line, the tables. The unit is the uncertainty from the voltages. The Gibbs energy lies at 0, the entropy at 1.0, the heat at 0.8 and the heat capacity at 0.9. A grey "
            "band goes from -1 to 1.")
def away(c):
    page(c, FULL, 2.4)
    f = graph(c, (-2, 2), (0, 4), (3.2, 1.25, 12.4, 5.6), (-2, -1, 0, 1, 2), (), "our value minus the tables, in our own uncertainty", xl=["−2", "−1", "0", "1", "2"], grid=False)
    a, b = f(-1, 0), f(1, 4)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint("ink", 0.9))
    c.segment(f(0, 0), f(0, 4), width=0.9)
    for k, (v, words) in enumerate(zip(AWAY, ("Gibbs energy", "entropy", "heat", "heat capacity"), strict=True)):
        y = 3.5 - k
        c.segment(f(0, y), f(v, y), width=1.6, color="accent")
        c.circle(f(v, y), 0.1, color="accent", fill="accent", layer=MARK)
        c.text((0.5, f(0, y)[1]), STRUT + words, pos="right", gap=0)
