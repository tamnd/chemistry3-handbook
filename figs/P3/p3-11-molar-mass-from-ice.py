"""P3, Chapter 11, fig:osm-molar-mass. Ten grams of six substances in 100 g of water: the lowering against the molar mass."""

from _p3_11 import BRINE, MASS, SUGAR, curve, dot, draw, graph, lowering, page, words

from chb.figlib import WIDE, figure


@figure("p3-11-molar-mass-from-ice", size=(WIDE, 3.2), aspect="auto", kind="graph",
        alt="Lowering of the freezing point by 10 grams in 100 grams of water against the molar mass. The ideal curve falls like one over M. Ethanol, glycerol, glucose and cane sugar lie close to it. Table salt at 58 lies at 5.9 kelvin and calcium chloride at 111 lies at 5.1 kelvin, far above the curve.")
def molar(c):
    page(c, WIDE, 3.2)
    f = graph(c, (0, 360), (0, 6.5), (1.2, 1.25, 10.3, 7.1), [0, 50, 100, 150, 200, 250, 300, 350], [0, 1, 2, 3, 4, 5, 6], "molar mass in g/mol", "lowering in K by 10 g in 100 g of water", left=0.9)
    draw(c, f, curve(lambda m: 186 / m, 186 / 6.5, 360), SUGAR, 1.8)
    got = {}
    for s, name, dx, dy, pos in (("ethanol", "ethanol", 5, 0.25, "right"), ("glycerol", "glycerol", 5, 0.25, "right"), ("glucose", "glucose", 0, 0.42, "center"), ("sucrose", "cane sugar", 0, 0.42, "center"),
                                 ("NaCl", "table salt", 7, 0.05, "right"), ("CaCl2", "calcium chloride", 7, 0.05, "right")):
        d = got[s] = lowering(s, 100 / MASS[s])
        col = BRINE if "Cl" in s else SUGAR
        if col == BRINE:
            c.segment(tuple(f(MASS[s], 186 / MASS[s])), tuple(f(MASS[s], d)), color=BRINE, width=0.8, dash="dotted")
        dot(c, f(MASS[s], d), col, 0.095)
        words(c, *f(MASS[s] + dx, d + dy), name, col, pos=pos)
    assert [round(got[s], 2) for s in ("NaCl", "CaCl2", "glucose", "sucrose")] == [5.86, 5.12, 1.05, 0.56], got
    words(c, *f(205, 2.05), "ideal rule, whole molecules", "mutedtext", pos="right", size="footnotesize")
    c.segment(tuple(f(203, 2.0)), tuple(f(150, 186 / 150 + 0.05)), color="muted", width=0.6)
