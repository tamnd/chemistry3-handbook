"""S15, Chapter 1, fig:gra-ten-and-ten. Ten eggs and ten walnuts on two scales. The masses are chosen round numbers."""

from _s15 import MARK, STRUT, page, pocket_scale
from _s15_01b import bowl, egg, walnut

from chb.figlib import FULL, figure

EGG, NUT = 60, 12                                 # g
assert EGG / NUT == (10 * EGG) / (10 * NUT) == 5


@figure("s15-01-ten-and-ten", size=(FULL, 2.1), kind="drawing",
        alt="On the left a bowl with ten eggs on a scale that shows 600 g, and one egg of 60 g. On the right a bowl with ten walnuts on a scale that shows 120 g, and one walnut of 12 g. "
            "Between them the words: 10 and 10, 5 times as heavy.")
def bowls(c):
    page(c, FULL, 2.1)
    for x, words, one, name, draw, size in ((3.3, "600 g", "60 g", "ten eggs", egg, 1.0), (10.2, "120 g", "12 g", "ten walnuts", walnut, 0.6)):
        top = pocket_scale(c, x, 0.75, words, 3.0)
        rows = ((4, 0.9), (3, 1.27), (2, 1.65), (1, 2.02)) if draw is egg else ((4, 0.86), (3, 1.14), (2, 1.42), (1, 1.7))
        gap = 0.45 if draw is egg else 0.33
        for n, v in reversed(rows):
            for k in range(n):
                draw(c, x + gap * (k - (n - 1) / 2), top + v)
        bowl(c, x, top, 2.7, 0.75)
        c.text((x, 0.35), STRUT + name)
        u = x - 2.4 if draw is egg else x + 2.4
        draw(c, u, 2.55)
        c.text((u, 2.0), "one:", size="footnotesize", color="mutedtext")
        c.text((u, 1.55), one)
    c.text((6.75, 3.6), "10 and 10", color=MARK)
    c.text((6.75, 3.1), "5 times as heavy", color=MARK, size="footnotesize")
