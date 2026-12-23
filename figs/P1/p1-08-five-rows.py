"""P1, Chapter 8, fig:pul-five-rows. The first prices of 1958 in the rows 2 to 6, and three steps in each row."""

from _p1_08 import LEFT, PULL, PUSH
from _p1_08_moore import FIRST58, GROUPS, ROWS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHADE = {2: LEFT, 3: PULL, 4: "#6B4E9B", 5: "ink", 6: PUSH}
STEPS = (("2 to 13", 1, 2, LEFT), ("15 to 16", 4, 5, PULL), ("14 to 15", 3, 4, PUSH))
E = {n: [FIRST58[s] for s in names] for n, names in ROWS.items()}
JUMP = {name: [round(E[n][b] - E[n][a], 3) for n in E] for name, a, b, _ in STEPS}
assert JUMP == {"2 to 13": [-1.024, -1.660, -0.111, 0.093, 0.896], "15 to 16": [-0.916, -0.127, -0.060, 0.371, 1.143],
                "14 to 15": [3.274, 2.335, 1.930, 1.297, -0.128]}


@figure("p1-08-five-rows", size=(FULL, 3.0), kind="graph",
        alt="Two graphs. Left: the first ionization energies of 1958 for the main groups, one line for each of the rows 2 to 6. "
            "The line of row 2 is the highest and has two clear steps down. In the lower rows the lines are flatter, and that "
            "of row 6 has a gap at astatine. Right: the size of three steps against the row. The step from group 2 to 13 and "
            "that from 15 to 16 are below zero in the rows 2, 3 and 4 and above zero in 5 and 6. The step from 14 to 15 falls "
            "from 3.3 to just below zero.")
def rows(c):
    f = ph.Frame(c, (0.6, 9.1), (0, 23), box=(0, 0, 5.3, 5.0))
    f.axes(r"\text{group}", r"E_\mathrm{i}", "", "eV", xticks=range(1, 9), yticks=(0, 5, 10, 15, 20), grid=False,
           xticklabels=[str(g) for g in GROUPS])
    for n, es in E.items():
        pts = [(k, e) for k, e in enumerate(es, 1) if e]
        for (k, e), (k2, e2) in zip(pts, pts[1:], strict=False):
            f.curve(((k, k2), (e, e2)), color=SHADE[n], width=1.1, dash="dashed" if k2 - k > 1 else None)
        for k, e in pts:
            c.point(f(k, e), color=SHADE[n], r=1.7)
        c.text(f(8.2, es[-1]), ("row 2" if n == 2 else str(n)), pos="right", color=SHADE[n], gap=2, size="footnotesize")
    c.text(f(1.3, 20.6), "(a)", pos="right", gap=0)
    g = ph.Frame(c, (1.6, 6.4), (-2.3, 3.9), box=(7.5, 0, 11.6, 5.0))
    g.axes(r"\text{row}", r"\text{step}", "", "eV", xticks=(2, 3, 4, 5, 6), yticks=(-2, -1, 0, 1, 2, 3), grid=False)
    c.segment(g(1.6, 0), g(6.4, 0), color="muted", width=0.8)
    for name, _, _, colour in STEPS:
        g.curve((tuple(E), JUMP[name]), color=colour, width=1.1)
        for n, d in zip(E, JUMP[name], strict=True):
            c.point(g(n, d), color=colour, r=2.0)
    c.text(g(3.75, 2.75), "14 to 15", pos="center", color=PUSH, size="footnotesize")
    c.text(g(3.55, -1.35), "2 to 13", pos="right", color=LEFT, size="footnotesize")
    c.text(g(2.15, 0.35), "15 to 16", pos="right", color=PULL, size="footnotesize")
    c.text(g(6.3, 3.6), "(b)", pos="left", gap=0)
