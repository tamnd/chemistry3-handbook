"""P3, Chapter 11, fig:osm-lowering-of-four. Lowering of the freezing point against molality for four solutes."""

from _p3_11 import BRINE, CHLORIDE, LOWERINGS, SODIUM, SUGAR, curve, dot, draw, graph, lowering, page, words

from chb.figlib import WIDE, figure


@figure("p3-11-lowering-of-four", size=(WIDE, 3.4), aspect="auto", kind="graph",
        alt="Lowering of the freezing point against molality up to 1 mole in a kilogram, with dots and curves. Calcium chloride reaches 5.9 kelvin, table salt 3.4, cane sugar 2.06 and magnesium sulfate 2.02. Three thin straight lines are the ideal rule for one, two and three particles.")
def four(c):
    page(c, WIDE, 3.4)
    f = graph(c, (0, 1), (0, 6), (1.2, 1.25, 8.7, 7.65), [0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 1, 2, 3, 4, 5, 6], "moles of the solute in 1 kg of water", "lowering in K", left=1.0)
    for i in (1, 2, 3):
        end = min(1.0, 6 / (1.86 * i))
        draw(c, f, [(0, 0), (end, 1.86 * i * end)], "muted", 0.9, "dashed")
        words(c, *f((1.0, 1.0, 1.0)[i - 1] + 0.015, 1.86 * i - (0.36 if i == 1 else 0)), f"ideal, {i}", "mutedtext", pos="right", size="footnotesize")
    for name, col, hollow, words_, dy in (("CaCl2", BRINE, False, "calcium chloride", 0), ("NaCl", SODIUM, False, "table salt", 0), ("sucrose", SUGAR, False, "sugar", 0.28), ("MgSO4", CHLORIDE, True, "Epsom salt", -0.13)):
        draw(c, f, curve(lambda m, n=name: lowering(n, m), 0, 1, 80), col, 1.6)
        for m, q in LOWERINGS[name]:
            if 0.05 <= m <= 1.0:
                dot(c, f(m, m * q), col, 0.075, hollow)
        if name == "CaCl2":
            words(c, *f(0.79, 5.5), words_, col, pos="left")
        elif name == "NaCl":
            words(c, *f(1.015, lowering(name, 1.0)), words_, col, pos="right", size="footnotesize")
        else:
            words(c, *f(1.015, lowering(name, 1.0) + dy), words_, col, pos="right", size="footnotesize")
