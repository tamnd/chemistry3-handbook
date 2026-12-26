"""O3, Chapter 11, fig:ipr-energy-of-a-pair. The energy of a pair of single charges in ethanol and in water, against the distance."""

from _o3_11 import GREY, LIQUIDS, OUT, POOR, PULL, RT, STRUT, cost, graph, page, words
from chb.figlib import FULL, figure


@figure("o3-11-energy-of-a-pair", size=(FULL, 2.5), kind="graph",
        alt="Two curves that rise towards zero from the left. The one for ethanol is much deeper: minus 19 kilojoules per mole at 3 ångström. The one for water begins at minus 6. A dashed line marks RT. Water crosses it at 7 ångström and ethanol at 23.")
def views(c):
    page(c, FULL, 2.5)
    f = graph(c, (1.7, 1.35, 11.2, 5.25), (0, 40), (-20, 2), "distance of the two charges, Å", "energy of the pair, kJ/mol", range(0, 41, 10), range(-20, 1, 5))
    for name, ink, dash in (("ethanol", OUT, "dashed"), ("water", POOR, "solid")):
        eps = LIQUIDS[name][0]
        f.curve(lambda r, eps=eps: -cost(eps, r), 2.95, 40, color=ink, width=1.6, dash=dash)
        r = PULL / (eps * RT)
        c.circle(tuple(f(r, -RT)), 0.09, fill="white", color=ink, width=1.1)
    f.curve(([0, 40], [-RT, -RT]), color=GREY, width=0.8, dash="dotted")
    words(c, 11.4, f(0, -RT)[1], "$RT$ deep", "mutedtext")
    words(c, *f(5.5, -12), "ethanol", OUT)
    c.text(tuple(f(23.1, -4.4)), STRUT + "23 Å", color=OUT)
    c.text(tuple(f(8.4, -4.5)), STRUT + "7 Å", color=POOR)
    words(c, *f(12.5, 0.75), "water", POOR)
