"""T1, Chapter 1. The answer to the prediction: two bars of equal length, before and after."""

from _t1 import GREY, WATER, page, tint, words

from chb.figlib import FILL, FULL, MARK, figure

H = 1.95
COFFEE, GROUNDS = "#8A4B14", "#3F2A1A"
BEFORE = [("water 300 g", 300, WATER, 0.7), ("18", 18, GROUNDS, 0.45)]
AFTER = [("coffee 260 g", 260, COFFEE, 0.6), ("grounds 54", 54, GROUNDS, 0.45), ("", 4, GREY, 0.3)]
assert sum(b[1] for b in BEFORE) == sum(a[1] for a in AFTER) == 318


@figure("t1-01-where-are-forty-grams", size=(FULL, H), kind="drawing",
        alt="Two bars of equal length. Before: water 300 g and powder 18 g. After: coffee in the pot 260 g, wet grounds 54 g and steam 4 g. A brace marks the last two parts: 58 g are not in the pot.")
def way(c):
    page(c, FULL, H)
    k, x0 = 11.0 / 318, 1.7
    for y, name, parts in ((3.1, "before", BEFORE), (1.5, "after", AFTER)):
        words(c, x0 - 0.15, y + 0.4, name, pos="left")
        x = x0
        for text, g, colour, t in parts:
            c.path([(x, y), (x + k * g, y), (x + k * g, y + 0.8), (x, y + 0.8)], closed=True, color="ink", width=0.8,
                   fill=tint(colour, t), layer=FILL)
            if text:
                words(c, x + k * g / 2, y + 0.4, text)
            x += k * g
    end = x0 + 318 * k
    a, b = x0 + 260 * k, x0 + 314 * k
    c.brace((end, 1.4), (a, 1.4), "", math=False)
    words(c, end, 0.85, "58 g are not in the pot", pos="left")
    words(c, end + 0.55, 2.52, "steam 4 g", pos="left", colour="mutedtext")
    words(c, end - 9 * k, 4.2, "powder")
    assert MARK
