"""Q2, Chapter 6, fig:ens-constant. The constant of the shift, computed and from the tables, on a scale of equal factors against 1000/T."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, figure, filled, graph, log10, page, ring, words
from _q2_06_runs import book, change, constant, shift

H = 3.4
GASES = shift()
TOP = 8


@figure("q2-06-constant-against-temperature", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 12.9, 7.5), (0.6, 3.5), (-1, TOP), [1, 1.5, 2, 2.5, 3], [0, 2, 4, 6, 8], r"1000 K$/T$",
              r"$K_p$ of CO + H$_2$O $\rightleftharpoons$ CO$_2$ + H$_2$", yticklabels=["1", "$10^2$", "$10^4$", "$10^6$", "$10^8$"])
    c.segment(g(0.6, 0), g(3.5, 0), color=GREY, width=0.9)
    ours = [(1000 / t, log10(constant(change(GASES, t)["G"], t))) for t in range(290, 1621, 10)]
    c.path([g(*p) for p in ours], color=HYBRID, width=1.4)
    c.path([g(1000 / t, log10(constant(v, t))) for t, v in book().items()], width=1.0, dash="dashed")
    for t, v in book().items():
        if t in (298.15, 400, 500, 600, 800, 1000, 1500):
            p, q = g(1000 / t, log10(constant(v, t))), g(1000 / t, log10(constant(change(GASES, t)["G"], t)))
            filled(c, p)
            ring(c, q)
            words(c, p[0] + 0.1, p[1] - 0.33, f"{t:.0f} K", pos="right", size=SMALL, color=GREY)
    words(c, *g(0.75, 7.2), "computed: B3LYP and def2-TZVP", pos="right", color=HYBRID)
    words(c, *g(0.75, 6.4), "from the tables of 1998", pos="right")
