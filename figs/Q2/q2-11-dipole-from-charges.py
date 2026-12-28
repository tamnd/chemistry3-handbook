"""Q2, Chapter 11, fig:chg-from-charges. Dipole moments from charges against the ones of the cloud."""

from _q2_11 import FULL, GREY, RULES, RULE_HUE, RULE_NAME, SMALL, computed, dipole, dipole_of, graph, page, steps, words

from chb.figlib import figure


@figure("q2-11-dipole-from-charges", size=(FULL, 3.0), kind="graph",
        alt="A graph with a line on which both dipole moments are equal. The points of the fit to the field lie on the line. The points of the other four rules lie off it, "
            "each rule on its own side.")
def fig(c):
    page(c, FULL, 3.0)
    six = ("dimethyl-ether", "ammonia", "methanol", "water", "formaldehyde", "acetone")
    d = {r: [(dipole(s), dipole_of(s, r)) for s in six] for r in RULES}
    top = steps(0, max(v for r in d.values() for p in r for v in p) * 1.03, 1)[-1]
    f = graph(c, (1.3, 1.25, 9.6, 6.6), (0, top), (0, top), range(0, int(top) + 1), range(0, int(top) + 1), "dipole moment of the cloud, D", "from the charges, D")
    c.segment(f(0, 0), f(top, top), color=GREY, width=1.0, dash="dashed")
    for i, r in enumerate(RULES):
        computed(c, [f(*p) for p in d[r]], color=RULE_HUE[r])
        miss = sum(abs(a - b) for a, b in d[r]) / 6
        y = 5.6 - 0.75 * i
        computed(c, [(10.2, y)], color=RULE_HUE[r])
        words(c, 10.45, y, RULE_NAME[r], pos="right", gap=0)
        words(c, 13.2, y, f"{miss:.2f} D", pos="left", gap=0)
    words(c, 13.2, 6.35, "mean miss", pos="left", gap=0, size=SMALL)
