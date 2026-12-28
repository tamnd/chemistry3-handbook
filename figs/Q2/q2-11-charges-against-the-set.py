"""Q2, Chapter 11, fig:chg-set. The oxygen atom of methanol by five rules in four sets."""

from _q2_11 import (FULL, GREY, RULES, RULE_HUE, RULE_NAME, SETS, SET_NAME, SMALL, computed, functions, graph, oxygen, page, spread,
                    steps, words)

from chb.figlib import figure


@figure("q2-11-charges-against-the-set", size=(FULL, 2.9), kind="graph",
        alt="Five lines over four sets of functions. The lines of Hirshfeld, of the intrinsic orbitals and of the fit to the field are nearly flat after the first set. The "
            "lines of Mulliken and of Löwdin go on moving and change by several tenths.")
def fig(c):
    page(c, FULL, 2.9)
    q = {r: [oxygen("methanol", r, b) for b in SETS] for r in RULES}
    all_ = [v for row in q.values() for v in row]
    t = steps(min(all_), max(0, max(all_)), 0.2 if max(all_) - min(all_) < 1.6 else 0.5)
    f = graph(c, (1.4, 1.1, 10.7, 6.3), (-0.25, 3.25), (t[0], t[-1]), [], t, "", "charge of oxygen, $e$")
    for i, b in enumerate(SETS):
        words(c, f(i, 0)[0], 0.75, SET_NAME[b])
        words(c, f(i, 0)[0], 0.28, f"{functions('methanol', b)} functions", size=SMALL, color=GREY)
    for y, r in zip(spread([f(0, q[r][-1])[1] for r in RULES], 0.5), RULES):
        c.path([f(i, v) for i, v in enumerate(q[r])], color=RULE_HUE[r], width=1.7)
        computed(c, [f(i, v) for i, v in enumerate(q[r])], color=RULE_HUE[r])
        words(c, 10.95, y, RULE_NAME[r], pos="right", color=RULE_HUE[r])
