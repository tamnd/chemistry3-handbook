"""E3, Chapter 9, fig:nos-key. From all volatile substances of foods to the ones that carry one smell."""

from _e3_09 import FULL, GREY, INK, SMELL, figure, lines, page, tint, words


@figure("e3-09-key-odorants", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three cards that get smaller, with arrows between them: about 10,000 volatile substances in foods, about 230 key odorants, "
            "3 to 40 in one food. Below the last one stands coffee, 27.")
def key(c):
    page(c, FULL, 1.95)
    cards = ((2.25, 2.0, 1.75, "10,000", ("volatile substances", "in all foods"), 0.92), (7.05, 1.65, 1.4, "230", ("that matter", "for a smell"), 0.8), (11.5, 1.45, 1.1, "3 to 40", ("in one food",), 0.62))
    for k, (x, a, b, n, what, shade) in enumerate(cards):
        c.rounded_rect(x - a, 2.75 - b, x + a, 2.75 + b, 0.12, fill=tint(SMELL, shade), color=SMELL, width=1.2)
        lines(c, x, 2.75, (n if k == 2 else "about " + n, *what), INK, leading=0.55)
        if k < 2:
            y = cards[k + 1]
            c.path([(x + a + 0.12, 2.75), (y[0] - y[1] - 0.12, 2.75)], color=GREY, width=1.8, arrow="->")
    words(c, 11.5, 0.75, "roasted coffee: 27", color="mutedtext")
    words(c, 4.9, 0.4, "measured, weighed against thresholds, tested", color="mutedtext", size="footnotesize")
