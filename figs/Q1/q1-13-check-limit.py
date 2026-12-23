"""Q1, Chapter 13, fig:scf-check-limit. HeH+ with four sets of functions, in two ways, for a question."""
from _q1_13 import FULL, ONE, SQUARE, frame, page, rows

from chb.figlib import figure


@figure("q1-13-check-limit", size=(FULL, 2.6), kind="graph",
        alt="The energy of HeH plus against the number of functions, 2, 4, 10 and 60. One determinant: minus 2.842, minus 2.910, minus 2.924 and minus 2.933. All arrangements: minus 2.851, minus 2.932, minus 2.961 and minus 2.977.")
def two_ways(c):
    page(c, FULL, 2.6)
    data = [r for r in rows("sets.csv") if r["molecule"] == "HeH+" and r["functions"] in ("2", "4", "10", "60")]
    assert len(data) == 4
    f = frame(c, (0.6, 4.4), (-3, -2.83), (1.7, 1.35, 10.4, 5.9))
    f.axes("", "", xticks=range(1, 5), xticklabels=[r["functions"] for r in data], yticks=(-3, -2.95, -2.9, -2.85), over=0.2)
    c.text((6.05, 0.4), "number of functions")
    c.text((0.1, 6.35), "energy, in $E_\\mathrm{h}$", pos="right", gap=0, color="muted")
    for key, colour, up in (("one_determinant_hartree", ONE, True), ("all_arrangements_hartree", SQUARE, False)):
        pts = [(i + 1, float(r[key])) for i, r in enumerate(data)]
        c.path([f(*p) for p in pts], color=colour, width=1.5)
        for p in pts:
            f.point(*p, color=colour, r=2.6)
            c.text(f(*p), f"$-${-p[1]:.3f}", pos="above right" if up else ("below left" if p[0] > 1 else "below"), gap=3 if up or p[0] > 1 else 6, color=colour, size="footnotesize", tick=True)
    c.text((10.6, f(0, -2.921)[1]), "one determinant", pos="right", gap=0, color=ONE)
    c.text((10.6, f(0, -2.9775)[1]), "all arrangements", pos="right", gap=0, color=SQUARE)
