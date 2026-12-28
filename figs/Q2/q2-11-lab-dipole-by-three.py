"""Q2, Chapter 11, fig:chg-lab-dipole. The empty sheet for the lab, with the line of equal values and the measured dipole moment of water."""

from _q2_11 import BACK, FULL, GREY, HYBRID, MU, RULES, SETS, SET_NAME, SMALL, dipole, dipole_of, graph, measured, page, words

from chb.figlib import figure


@figure("q2-11-lab-dipole-by-three", size=(FULL, 3.3), kind="graph",
        alt="An empty graph with fine squares. Both axes go from 0 to 3 debye. A dashed line shows equal values. Two thin upright lines carry the names of two sets, and each has a "
            "filled dot at the measured 1.86 debye, above the dashed line for STO-3G and below it for 6-31G*.")
def fig(c):
    page(c, FULL, 3.3)
    two = SETS[:2]
    assert max(dipole_of("water", r, b) for b in two for r in RULES) < 2.5 and [round(dipole("water", b), 2) for b in two] == [1.66, 2.09]
    f = graph(c, (1.3, 1.25, 13.0, 7.35), (0, 3), (0, 3), [0, 0.5, 1, 1.5, 2, 2.5, 3], [0, 0.5, 1, 1.5, 2, 2.5, 3], "dipole moment of the cloud, D", "from the charges, D")
    for i in range(31):
        c.segment(f(i / 10, 0), f(i / 10, 3), color="#E5E7EB", width=0.5, layer=BACK)
        c.segment(f(0, i / 10), f(3, i / 10), color="#E5E7EB", width=0.5, layer=BACK)
    c.segment(f(0, 0), f(3, 3), color=GREY, width=1.1, dash="dashed")
    for b in two:
        u = f(dipole("water", b), 0)[0]
        c.segment((u, 1.25), (u, 7.0), color=HYBRID, width=0.8)
        measured(c, [f(dipole("water", b), MU["water"])])
        words(c, u - 0.12 if b == two[0] else u + 0.12, 6.8, SET_NAME[b], pos="left" if b == two[0] else "right", gap=0, size=SMALL)
