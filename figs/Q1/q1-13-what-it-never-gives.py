"""Q1, Chapter 13, fig:scf-never-gives. H2 at 1.4 bohr: one determinant and all arrangements, for five sets of functions."""
from _q1_13 import FULL, KINETIC, ONE, SQUARE, TOTAL, frame, page, rows

from chb.figlib import figure

EXACT = -1.1745


@figure("q1-13-what-it-never-gives", size=(FULL, 2.9), kind="graph",
        alt="The energy of H2 against the number of functions, 2, 4, 10, 28 and 60. The blue points of one determinant fall from minus 1.117 to minus 1.133 and lie on a level line at the end. "
            "The purple points of all arrangements fall from minus 1.137 to minus 1.174, near to the dashed line of the exact energy at minus 1.1745. A red arrow marks the gap of 0.041.")
def limit(c):
    page(c, FULL, 2.9)
    data = [r for r in rows("sets.csv") if r["molecule"] == "H2"]
    f = frame(c, (0.6, 5.4), (-1.18, -1.11), (1.7, 1.35, 10.6, 6.6))
    f.axes("", "", xticks=range(1, 6), xticklabels=[r["functions"] for r in data], yticks=(-1.18, -1.16, -1.14, -1.12), over=0.2)
    c.text((6.15, 0.4), "number of functions")
    c.text((0.1, 7.05), "energy, in $E_\\mathrm{h}$", pos="right", gap=0, color="muted")
    c.segment(f(0.6, EXACT), f(5.4, EXACT), color=TOTAL, width=1.1, dash="dashed")
    for key, colour in (("one_determinant_hartree", ONE), ("all_arrangements_hartree", SQUARE)):
        pts = [(i + 1, float(r[key])) for i, r in enumerate(data)]
        c.path([f(*p) for p in pts], color=colour, width=1.5)
        for p in pts:
            f.point(*p, color=colour, r=2.6)
    low = float(data[-1]["one_determinant_hartree"])
    assert round(low - EXACT, 3) == 0.041
    c.path([f(5.25, low), f(5.25, EXACT)], color=KINETIC, width=1.2, arrow="<->")
    c.text((10.75, f(0, (low + EXACT) / 2)[1]), "0.041", pos="right", gap=0, color=KINETIC)
    c.text((10.75, f(0, low)[1] + 0.1), "one determinant", pos="right", gap=0, color=ONE)
    c.text((10.75, f(0, EXACT)[1] - 0.05), "exact", pos="right", gap=0)
    c.text(f(2.15, -1.1585), "all arrangements", pos="below left", color=SQUARE)
