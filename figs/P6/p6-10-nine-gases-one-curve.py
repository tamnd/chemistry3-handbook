"""P6, Chapter 10, fig:vir-one-curve. B of ten gases in the units of their critical points."""

from _p6_10 import ARGON, CRITICAL, ENERGY, FULL, GASES, GREY, MANY, MARK, MEASURED, R, graph, page, rect, words

from chb.figlib import figure


@figure("p6-10-nine-gases-one-curve", size=(FULL, 3.0), kind="graph",
        alt="Dots of nine gases fall on one curve. It passes minus 0.33 at the critical temperature, crosses zero near 2.7 "
            "times that and flattens out. Helium, with open squares, runs higher at first and crosses zero at 4.5. The dashed "
            "line of van der Waals lies over the nine gases in the cold and crosses zero at 3.4.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.3, 11.3, 6.3), (0.5, 8), (-1.0, 0.2), (1, 2, 3, 4, 5, 6, 7, 8), (-1.0, -0.8, -0.6, -0.4, -0.2, 0, 0.2), "$T/T_\\mathrm{c}$", "$B(T)\\,p_\\mathrm{c}/(RT_\\mathrm{c})$")
    c.segment(f(0.5, 0), f(8, 0), color=GREY, width=0.7)
    f.curve(lambda x: 1 / 8 - 27 / (64 * x), 0.5, 8, color=MANY, width=1.6, dash="dashed")
    for gas, row in [*GASES.items(), ("Ar", ARGON)]:
        tc, pc = CRITICAL[gas]
        pts = [(t / tc, b * pc / (10 * R * tc)) for t, b in row]
        for x, y in (p for p in pts if p[0] <= 8 and p[1] > -1.0):
            px, py = f(x, y)
            if gas == "He":
                rect(c, px - 0.07, py - 0.07, px + 0.07, py + 0.07, color=ENERGY, fill="white", k=1, width=1.1, layer=MARK)
            else:
                c.circle((px, py), 0.045, color=MEASURED, width=0.3, fill=MEASURED, layer=MARK)
    words(c, *f(3.4, -0.13), "nine gases", pos="right")
    words(c, *f(6.6, -0.12), "helium", pos="right", color=ENERGY)
    words(c, *f(1.05, -0.75), "van der Waals", pos="right", color=MANY)
