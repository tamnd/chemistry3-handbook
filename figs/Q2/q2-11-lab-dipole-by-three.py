"""Q2, Chapter 11, fig:chg-lab-dipole. The empty sheet for the lab, with the line of equal values and the measured dipole moments."""

from _q2_11 import BACK, FULL, GREY, HYBRID, MU, RULES, SMALL, dipole, dipole_of, graph, measured, page, words

from chb.figlib import figure


@figure("q2-11-lab-dipole-by-three", size=(FULL, 3.3), kind="graph",
        alt="An empty graph with fine squares. Both axes go from 0 to 4 debye. A dashed line shows equal values. Six thin upright lines carry the names of the molecules, and each has a "
            "filled dot for the measured value near the dashed line.")
def fig(c):
    page(c, FULL, 3.3)
    six = ("dimethyl-ether", "ammonia", "methanol", "water", "formaldehyde", "acetone")
    assert max(dipole_of(s, r) for s in six for r in RULES) < 6 and max(map(dipole, six)) < 3.6
    top = 4 if max(dipole_of(s, r) for s in six for r in RULES) < 4 else 6
    f = graph(c, (1.3, 1.25, 13.0, 7.35), (0, 3.6), (0, top), [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], range(top + 1), "dipole moment of the cloud, D", "from the charges, D")
    for i in range(37):
        c.segment(f(i / 10, 0), f(i / 10, top), color="#E5E7EB", width=0.5, layer=BACK)
    for i in range(5 * top + 1):
        c.segment(f(0, i / 5), f(3.6, i / 5), color="#E5E7EB", width=0.5, layer=BACK)
    c.segment(f(0, 0), f(3.6, 3.6), color=GREY, width=1.1, dash="dashed")
    x = [f(dipole(s), 0)[0] for s in six]
    for i, (s, u) in enumerate(zip(six, x)):
        y = 4.6 + 0.48 * i
        c.segment((u, 1.25), (u, y + 0.15), color=HYBRID, width=0.7)
        measured(c, [f(dipole(s), MU[s])])
        words(c, u - 0.1, y, s.replace("-", " "), pos="left", gap=0, size=SMALL)
