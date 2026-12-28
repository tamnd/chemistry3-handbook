"""T4, Chapter 10, fig:ole-oxide-or-ash. Two ways down from ethene and oxygen: the depths to scale, the hills by hand."""

from _t4_10 import ASH, DOWN, FULL, GOOD, GREY, figure, graph, page, says, smooth, words

H = 3.5


@figure("t4-10-oxide-or-ash", size=(FULL, H), aspect="auto", kind="graph",
        alt="In the middle ethene with oxygen at height 0. To the left a low hill leads to the ring at minus 105 kilojoules per mole. To the right a higher hill "
            "leads down to carbon dioxide and water at minus 1323.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.6, 1.0, 13.0, 7.9), (0, 10), (-1400, 300), [], [-1400, -1000, -500, 0], "", "heat in kJ for each mole of ethene", low=0.5)
    c.path([g(0, 0), g(10, 0)], color=GREY, width=0.8, dash="dashed")
    ring, ash = DOWN["ring"], DOWN["ash"]
    c.path([g(x, y) for x, y in smooth([(4.6, 0), (3.6, 90), (2.4, ring), (0.8, ring)])], color=GOOD, width=2.0)
    c.path([g(x, y) for x, y in smooth([(5.4, 0), (6.4, 210), (8.0, ash), (9.6, ash)])], color=ASH, width=2.0)
    c.path([g(4.6, 0), g(5.4, 0)], color="ink", width=2.4)
    words(c, *g(5.0, -110), ["ethene", "and oxygen"])
    words(c, *g(1.6, -215), ["the ring", "−105"], colour=GOOD)
    words(c, *g(8.95, -1160), ["carbon dioxide", "and water −1323"], colour=ASH)
    words(c, *g(3.4, 165), "low hill on silver", colour=GOOD)
    words(c, *g(7.75, 215), "higher hill", colour=ASH)
    says(c, 13.2, 0.35, "computed from tables; the hills are drawn by hand")
