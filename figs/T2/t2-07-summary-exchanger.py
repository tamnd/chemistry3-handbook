"""T2, Chapter 7, fig:hxr-summary-exchanger. The chapter in four small pictures."""

from _t2_07 import COLD, FULL, GREY, HEAT, STEEL, composite, figure, flux, graph, hatch, lines, page, rect, words


@figure("t2-07-summary-exchanger", size=(FULL, 3.3), kind="drawing",
        alt="Four small pictures. Two parallel falling lines: counter-flow keeps the step. Three gates in a row, of which the third is the thickest: the largest resistance decides. A steel wall with a "
            "layer: dirt adds a gate. Two curves that nearly touch: nothing across the pinch.")
def views(c):
    page(c, FULL, 3.3)
    for i, (title, more) in enumerate((("the step", "counter-flow keeps it"), ("the gates", "the largest decides"), ("the dirt", "it adds a gate"), ("the pinch", "nothing across"))):
        x = 0.35 + 3.3 * i
        c.rounded_rect(x, 1.9, x + 3.0, 6.6, 0.12, color=GREY, width=0.8)
        words(c, x + 1.5, 7.2, title)
        words(c, x + 1.5, 1.35, more, colour="mutedtext")
    g = graph(c, (0.75, 2.5, 3.05, 5.9), (0, 1), (0, 70), [], [], "", "", over=0.1)
    lines(c, g, [(i / 40, 60 - 30 * i / 40, 50 - 30 * i / 40) for i in range(41)], at=(0.4,))
    for a, w in ((4.1, 0.25), (4.75, 0.12), (5.3, 0.9)):
        hatch(c, a, 2.4, a + w, 6.1)
    flux(c, (3.75, 4.25), (6.5, 4.25), "heat", width=1.6)
    rect(c, 7.6, 2.4, 8.2, 6.1, colour=STEEL, fill=STEEL, k=0.5, width=0.8)
    hatch(c, 8.2, 2.4, 8.55, 6.1)
    flux(c, (7.05, 4.25), (9.8, 4.25), "heat", width=1.6)
    h = graph(c, (10.6, 2.5, 13.0, 5.9), (0, 600), (0, 200), [], [], "", "", over=0.1)
    c.path([h(*p) for p in composite("hot")], color=HEAT, width=2.0)
    c.path([h(q + 105, t) for q, t in composite("cold")], color=COLD, width=2.0)
    c.circle(h(225, 90), 0.3, color="ink", width=1.0)
    words(c, 6.8, 0.55, "First draw the two lines. Then compute.")
