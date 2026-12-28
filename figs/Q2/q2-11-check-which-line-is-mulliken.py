"""Q2, Chapter 11, fig:chg-check-lines. The carbon atom of formaldehyde by three rules without names."""

from _q2_11 import FULL, SETS, SET_NAME, atoms, charges, computed, graph, page, spread, steps, words

from chb.figlib import figure


@figure("q2-11-check-which-line-is-mulliken", size=(FULL, 2.4), kind="graph",
        alt="Three lines A, B and C over four sets of functions, without the names of the rules. One of them moves far more than the other two.")
def fig(c):
    page(c, FULL, 2.4)
    three = {"A": "intrinsic", "B": "Mulliken", "C": "Hirshfeld"}
    q = {n: [charges("formaldehyde", r, b)[0] for b in SETS] for n, r in three.items()}
    assert atoms("formaldehyde")[0][0] == "C"
    all_ = [v for row in q.values() for v in row] + [0]
    t = steps(min(all_), max(all_), 0.2 if max(all_) - min(all_) < 1.4 else 0.5)
    f = graph(c, (1.4, 0.95, 11.6, 5.0), (-0.25, 3.25), (t[0], t[-1]), [], t, "", "charge of carbon, $e$")
    for i, b in enumerate(SETS):
        words(c, f(i, 0)[0], 0.55, SET_NAME[b])
    for y, n in zip(spread([f(0, q[n][-1])[1] for n in q], 0.5), q):
        c.path([f(i, v) for i, v in enumerate(q[n])], width=1.6)
        computed(c, [f(i, v) for i, v in enumerate(q[n])], color="ink")
        words(c, 12.0, y, n, pos="right")
    assert max(max(v) - min(v) for n, v in q.items() if n != "B") < max(q["B"]) - min(q["B"])
