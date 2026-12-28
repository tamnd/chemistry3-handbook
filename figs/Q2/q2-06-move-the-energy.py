"""Q2, Chapter 6, fig:ens-move-the-energy. The still picture of the moving figure: the line of the constant for some shifts of the energy."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, figure, filled, graph, log10, page, words
from _q2_06_runs import book, change, constant, shift

H = 3.1
GASES = shift()


@figure("q2-06-move-the-energy", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 12.9, 6.7), (0.6, 3.5), (-2, 10), [1, 1.5, 2, 2.5, 3], [-2, 0, 2, 4, 6, 8, 10], r"1000 K$/T$", "$K_p$",
              yticklabels=["$10^{-2}$", "1", "$10^2$", "$10^4$", "$10^6$", "$10^8$", "$10^{10}$"])
    e = change(GASES)["E"]
    for d in (-20, -10, 0, 10, 20):
        pts = [(1000 / t, log10(constant(change(GASES, t, e + d)["G"], t))) for t in range(290, 1621, 10)]
        pts = [p for p in pts if -2 <= p[1] <= 10]
        c.path([g(*p) for p in pts], color=HYBRID, width=1.8 if d == 0 else 0.8)
        q = [p for p in pts if p[0] <= 3.36][0]
        words(c, g(q[0], 0)[0] + 0.12, g(0, q[1])[1], f"{d:+d}".replace("-", "$-$") if d else "0", pos="right", size=SMALL, color=HYBRID)
    for t, v in book().items():
        filled(c, g(1000 / t, log10(constant(v, t))))
    words(c, *g(0.75, 9.2), r"kJ/mol added to $\Delta E$", pos="right", color=HYBRID)
    words(c, *g(0.75, 8.0), "from the tables", pos="right", color=GREY)
