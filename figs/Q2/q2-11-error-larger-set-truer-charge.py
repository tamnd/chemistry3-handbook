"""Q2, Chapter 11, fig:chg-larger-set. The hope for a limit and the charges of the rule of halves."""

from _q2_11 import FULL, GRADIENT, GREY, HYBRID, LOW, SETS, SET_NAME, computed, exp, graph, np, oxygen, page, spread, steps, words

from chb.figlib import figure


@figure("q2-11-error-larger-set-truer-charge", size=(FULL, 2.6), kind="graph",
        alt="A dashed curve goes to a flat end. Three solid lines for the oxygen atoms of water, methanol and formaldehyde go up and down over four sets and reach no flat end.")
def fig(c):
    page(c, FULL, 2.6)
    q = {s: [oxygen(s, "Mulliken", b) for b in SETS] for s in ("water", "methanol", "formaldehyde")}
    all_ = [v for r in q.values() for v in r] + [0]
    t = steps(min(all_), max(all_), 0.2 if max(all_) - min(all_) < 1.4 else 0.5)
    f = graph(c, (1.4, 0.95, 10.5, 5.5), (-0.25, 3.25), (t[0], t[-1]), [], t, "", "charge of oxygen, $e$")
    for i, b in enumerate(SETS):
        words(c, f(i, 0)[0], 0.55, SET_NAME[b])
    a, b = q["water"][0], sum(v[1] for v in q.values()) / 3
    hope = [f(u, b + (a - b) * exp(-1.6 * u)) for u in np.linspace(0, 3.2, 50)]
    c.path(hope, color=GREY, width=1.4, dash="dashed")
    y = spread([f(0, v[-1])[1] for v in q.values()] + [hope[-1][1]], 0.5)
    for (s, v), color, u in zip(q.items(), (HYBRID, GRADIENT, LOW), y):
        c.path([f(i, w) for i, w in enumerate(v)], color=color, width=1.6)
        computed(c, [f(i, w) for i, w in enumerate(v)], color=color)
        words(c, 10.75, u, s, pos="right", color=color)
    words(c, 10.75, y[-1], "the hope", pos="right", color=GREY)
