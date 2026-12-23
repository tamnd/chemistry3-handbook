"""S15, Chapter 11, fig:bur-lab-spoons. The cup, the portions on paper, and the fizz that gets weaker."""

from _s15 import MARK, open_cup, page, pocket_scale, spoon
from _s15_11 import head, words

from chb.figlib import FULL, figure, tint


def paper(c, x, y, large):
    """A portion of soda on a piece of paper."""
    w, h = (0.36, 0.34) if large else (0.2, 0.18)
    c.path([(x - 0.42, y - 0.08), (x + 0.36, y - 0.08), (x + 0.42, y + 0.04), (x - 0.36, y + 0.04)], closed=True, width=0.6, fill="white")
    c.path([(x + w * u, y + h * (1 - abs(u) ** 1.7)) for u in [i / 8 - 1 for i in range(17)]], closed=True, width=0.6, fill=tint("ink", 0.88))


@figure("s15-11-lab-spoons", size=(FULL, 2.9), kind="apparatus",
        alt="Above is the same wide open cup three times. In the first many bubbles rise, in the second a few, in the third none. A person with safety glasses sits at the side of the cups, with the face beside the cup and not over it. Below lie five larger and twelve small portions of soda on pieces of paper, a pocket scale and a dry spoon.")
def f(c):
    page(c, FULL, 2.9)
    c.segment((0.2, 4.1), (10.6, 4.1), color="muted", width=0.8)
    for x, n, word in ((1.8, 13, "strong"), (5.2, 4, "weak"), (8.6, 0, "none")):
        open_cup(c, x, 4.1, 2.8, 1.8, 0.5)
        for i in range(n):
            u, v = (i * 0.618) % 1.0, (i * 0.38 + 0.1) % 1.0
            c.circle((x + (u - 0.5) * 2.1, 4.2 + 0.72 * v), 0.05 + 0.025 * (i % 3), n=16, width=0.6, fill="white")
        words(c, x, 6.35, word, color=MARK)
        words(c, x, 3.72, ("large portions", "small portions", "the end")[(1.8, 5.2, 8.6).index(x)])
    head(c, 12.2, 5.55, 0.5)
    words(c, 12.1, 3.55, ["the face stays", "at the side"])
    c.segment((0.2, 0.95), (13.25, 0.95), color="muted", width=0.8)
    for i in range(5):
        paper(c, 0.75 + 0.95 * i, 2.35, True)
    for i in range(12):
        paper(c, 0.75 + 0.95 * (i % 6), 1.75 - 0.6 * (i // 6), False)
    words(c, 3.1, 0.45, "5 portions of 0.50 g and 12 of 0.20 g")
    pocket_scale(c, 8.3, 0.95, "0.00 g", 2.6)
    spoon(c, 10.8, 1.2, 1.8, full=False)
    words(c, 8.3, 0.45, "scale")
    words(c, 11.7, 0.45, "dry spoon")
