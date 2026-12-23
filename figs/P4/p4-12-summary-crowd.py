"""P4, Chapter 12, fig:cro-summary. The five things that a liquid does to a reaction, on one page."""

from _p4_12 import ACT, FORWARD, FULL, MINUS, PLUS, WAY, card, crowd, ion, lines, math, page, partner, water

from chb.figlib import figure


@figure("p4-12-summary-crowd", size=(FULL, 3.4), kind="drawing",
        alt="Five cards. The cage: A and B side by side in a ring of water, about a hundred touches in a visit. The limit: A and a B with an arrow, 7.4 times ten to the "
            "ninth in water. The charges: a pull makes it a little faster and a push slower. The salt: equal signs rise, opposite signs fall. The hold: a solvent "
            "holds the start or the pass, and only the difference counts.")
def summary(c):
    page(c, FULL, 3.4)
    top, low = (4.55, 8.45), (0.2, 4.2)
    for x0, x1, (y0, y1), words in ((0.1, 6.6, top, "the cage"), (6.85, 13.35, top, "the limit"), (0.1, 4.35, low, "the charges"),
                                    (4.6, 8.85, low, "the salt"), (9.1, 13.35, low, "the hold on the hill")):
        card(c, x0, y0, x1, y1)
        c.text(((x0 + x1) / 2, y1 - 0.35), words, color=ACT)
    # the cage
    a, b = (1.75, 6.35), (2.35, 6.35)
    for p in crowd((0.35, 4.75, 3.75, 7.9), 0.27, fixed=[(*a, 0.3), (*b, 0.3)], seed=7, spread=1.03, shake=0.4):
        if math.dist(p, (2.05, 6.35)) < 1.45:
            water(c, *p, 0.27)
    partner(c, *a, "A", 0.29)
    partner(c, *b, "B", 0.29)
    lines(c, 5.15, 6.85, "visits are rare,", "but one visit", "has about 100", "touches", size="footnotesize")
    # the limit
    partner(c, 7.6, 6.6, "B", 0.29)
    partner(c, 9.2, 6.6, "A", 0.29)
    c.arrow((7.95, 6.6), (8.85, 6.6), color=WAY, width=2.2)
    c.label((11.35, 6.95), r"k_\mathrm{D} = \dfrac{8RT}{3\eta}", pos="center")
    c.label((10.1, 5.7), r"7.4 \times 10^{9}\ \mathrm{L\,mol^{-1}\,s^{-1}}", pos="center", size="footnotesize")
    c.text((10.1, 5.1), "in water at 25 °C", size="footnotesize", color="muted")
    # the charges
    for y, s, colour, words in ((3.0, "-", MINUS, "a little faster"), (1.75, "+", PLUS, "slower")):
        ion(c, 0.75, y, "+", 0.27)
        ion(c, 1.6, y, s, 0.27)
        c.text((2.1, y), words, pos="right", gap=0, size="footnotesize", color=colour)
    c.label((2.2, 0.75), r"0.72\ \mathrm{nm}:\ \text{pull}=RT", pos="center", size="footnotesize")
    # the salt
    o = (5.2, 2.15)
    c.segment(o, (8.1, 2.15), color="muted", width=0.8)
    for k, colour, words in ((1, PLUS, "equal signs"), (0, "muted", ""), (-1, MINUS, "opposite signs")):
        if k:
            c.arrow(o, (7.6, 2.15 + 0.85 * k), color=colour, width=2.0)
            c.text((6.7, 2.15 + 1.2 * k), words, size="footnotesize", color=colour)
    c.text((6.72, 0.45), "more salt to the right", size="footnotesize", color="muted")
    # the hold
    pts = [(9.5 + 3.4 * u, 1.75 + 1.3 * math.exp(-(((u - 0.5) / 0.17) ** 2)) - 0.3 * u) for u in [i / 60 for i in range(61)]]
    c.path(pts, color=ACT, width=2.0)
    c.arrow((9.75, 1.6), (9.75, 1.1), color=FORWARD, width=1.6)
    c.arrow((11.2, 2.7), (11.2, 2.2), color=FORWARD, width=1.6)
    lines(c, 11.22, 0.75, "only the difference", "of the two counts", size="footnotesize", step=0.36)
