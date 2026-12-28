"""Q2, Chapter 8, fig:sur-solvents-in-a-row. How much a smooth liquid lifts the pass above its place in the gas, by the ball of Born."""
from _q2_08 import FULL, INK, PAIR, figure, frame, lines, np, num, page


def balls(eps):
    """The two half balls of ex:sur-half-balls against one whole ball, all with 181 pm; the halves are 463 pm apart."""
    return PAIR * (1 - 1 / eps) * (1 / 362 - 2 * 0.25 / 362 - 0.25 / 463)


@figure("q2-08-solvents-in-a-row", size=(FULL, 3.0), kind="graph", 
        alt="A curve that starts at zero for empty space, rises steeply and becomes flat. It shows how much higher than in the gas the pass lies: 58 kJ/mol at the permittivity 2, 94 at 5, 111 at 20 and 115 at 78.")
def chart(c):
    page(c, FULL, 3.0)
    y = {e: balls(float(e)) for e in ("2", "5", "20", "78.4")}
    print("lift by two half balls", {k: round(v, 1) for k, v in y.items()})
    top = 140
    f = frame(c, (0, 82), (0, top), (1.5, 1.25, 12.9, 6.7))
    f.axes("", "", xticks=(2, 5, 20, 40, 60, 78.4), xticklabels=("2", "5", "20", "40", "60", "78"), yticks=range(0, top + 1, 20), over=0)
    xs = np.concatenate([np.linspace(1, 6, 100), np.linspace(6.1, 80, 100)])
    c.path(f.pts(xs, [balls(x) for x in xs]), color="ink", width=1.4)
    for e, v in y.items():
        c.point(f(float(e), v), color=INK, r=2.8)
        c.text(f(float(e), v), r"\strut " + num(v, 0), pos="right" if e == "2" else "below", gap=6)
    lines(c, 7.2, 0.4, "relative permittivity of the liquid")
    lines(c, 0.3, 7.2, "the pass above its place in the gas, kJ/mol", pos="right", size="footnotesize", color="muted")
