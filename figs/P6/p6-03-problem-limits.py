"""P6, Chapter 3, fig:prt-problem-limits. The sums of four molecules, to match with their levels."""

from _p6_03 import FACTOR, FULL, equal_steps, exp, graph, page, words

from chb.figlib import figure


@figure("p6-03-problem-limits", size=(FULL, 3.0), kind="graph",
        alt="Four curves of q against kT in the first gap, from 0 to 6. A lies flat at 3. B climbs from 1 and bends "
            "below 2. C climbs from 1, fast at first, and bends below 6. D climbs from 1 and becomes a straight "
            "line that goes on up.")
def f(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.3, 1.35, 11.8, 6.5), (0, 6), (0, 6.7), range(7), range(7), "$kT$ / first gap", "sum $q$")
    a = lambda t: exp(-1 / t) if t > 0.03 else 0.0
    for g, s, dash in ((lambda t: 3.0, "A", "solid"), (lambda t: 1 + a(t), "B", "dashed"), (lambda t: 1 + 5 * a(t), "C", "solid"),
                       (lambda t: equal_steps(1 / t)[0] if t > 0.03 else 1.0, "D", "dashed")):
        f.curve(g, 0, 6, color=FACTOR, width=1.5, dash=dash, n=300)
        words(c, 12.0, f(0, g(6))[1] + (0.12 if s == "D" else -0.12 if s == "C" else 0), s, pos="right")
