"""O3, Chapter 11, fig:ipr-winstein-line. The logarithm of the constant of two substances against Y."""

from _o3_11 import (
    INKS,
    LGK,
    ORDER,
    STRUT,
    TERT_25,
    Y,
    dots,
    graph,
    lg,
    page,
    slope,
    words,
)
from chb.figlib import FULL, figure


@figure("o3-11-winstein-line", size=(FULL, 2.7), kind="graph",
        alt="Two rising lines on a graph of the logarithm of the rate constant against Y. Eight full points of tert-butyl chloride lie on the lower line, two open points of tert-butyl bromide on the upper one. Both lines have nearly the same slope.")
def views(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.7, 1.35, 10.0, 5.75), (-2.5, 4), (-8, -1), "ionising power $Y$", r"$\lg k$, with $k$ in 1/s, at 25 °C", range(-2, 5), range(-8, 0, 2))
    f.curve(lambda y: LGK[80] + y, -2.4, 3.9, color=INKS[0], width=1.4)
    k0, m = lg(TERT_25[80] * 1e-5), slope(TERT_25, 100, 80)
    f.curve(lambda y: k0 + m * y, -2.4, 0.6, color=INKS[1], width=1.4, dash="dashed")
    dots(c, f, [Y[p] for p in ORDER], [LGK[p] for p in ORDER], INKS[0])
    dots(c, f, [Y[p] for p in TERT_25], [lg(k * 1e-5) for k in TERT_25.values()], INKS[1], hollow=True)
    words(c, *f(1.75, -4.45), r"\textit{tert}-butyl chloride, $m$ = 1", INKS[0])
    c.text(tuple(f(1.15, -2.15)), STRUT + r"\textit{tert}-butyl bromide, $m$ = 0.97", pos="left", gap=0, color=INKS[1])
    q = f(-1.98, LGK[100])
    words(c, q[0] + 0.25, q[1] - 0.12, "ethanol", "mutedtext", "footnotesize")
    q = f(3.55, LGK[0])
    words(c, q[0] + 0.25, q[1] - 0.12, "water", "mutedtext", "footnotesize")
    q = f(0, LGK[80])
    words(c, q[0] + 0.2, q[1] - 0.2, r"80 \% ethanol", "mutedtext", "footnotesize")
