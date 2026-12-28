"""Q2, Chapter 8, fig:sur-solvents-in-a-row. How much a smooth liquid lifts the pass above its place in the gas, from data/Q2/chloride-exchange."""
from _q2_08 import FULL, HYBRID, PAIR, computed, figure, frame, lines, np, num, page
from _q2_08_path import above


def balls(eps):
    """The two half balls of ex:sur-half-balls against one whole ball, all with 181 pm; the halves are 463 pm apart."""
    return PAIR * (1 - 1 / eps) * (1 / 362 - 2 * 0.25 / 362 - 0.25 / 463)


@figure("q2-08-solvents-in-a-row", size=(FULL, 3.0), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.0)
    gas = above("B3LYP gas")["0"]
    y = {e: above("B3LYP PCM " + e)["0"] - gas for e in ("2", "5", "20", "78.3553")}
    print("lift by the run", {k: round(v, 1) for k, v in y.items()}, "by two half balls", {k: round(balls(float(k)), 1) for k in y}, "SMD", round(above("B3LYP SMD")["0"] - gas, 1))
    top = 20 * (int(max(*y.values(), balls(80)) // 20) + 1)
    f = frame(c, (0, 82), (0, top), (1.5, 1.25, 12.9, 6.7))
    f.axes("", "", xticks=(2, 5, 20, 40, 60, 78.4), xticklabels=("2", "5", "20", "40", "60", "78"), yticks=range(0, top + 1, 20), over=0)
    xs = np.concatenate([np.linspace(1, 6, 100), np.linspace(6.1, 80, 100)])
    c.path(f.pts(xs, [balls(x) for x in xs]), color="ink", width=1.4)
    for e, v in y.items():
        computed(c, f(float(e), v), HYBRID, r=2.8)
        c.text(f(float(e), v), r"\strut " + num(v, 0), pos="right" if e == "2" else "above" if v > balls(float(e)) else "below", gap=6 if e == "2" else 5, color=HYBRID)
    lines(c, 7.2, 0.4, "relative permittivity of the liquid")
    lines(c, 0.3, 7.2, "the pass above its place in the gas, kJ/mol", pos="right", size="footnotesize", color="muted")
