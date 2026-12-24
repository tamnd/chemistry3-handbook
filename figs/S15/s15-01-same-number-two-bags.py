"""S15, Chapter 1, fig:gra-two-bags. 1, 5 and 10 coins in each of two bags. The still picture of interactive/same-number-two-bags."""

from _s15 import MARK, ONE, TWO, page, pile, pocket_scale

from chb.figlib import FULL, figure, tint

A, B = 2, 5                                       # g, one small coin and one large coin


def glass_bag(c, x, y, w, h, colour):
    """A bag that you can look into, with the middle of its foot at (x, y)."""
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=0.9, color=colour, fill=tint(colour, 0.93))
    c.segment((x - w / 2 - 0.08, y + h), (x + w / 2 + 0.08, y + h), width=1.6, color=colour)


@figure("s15-01-same-number-two-bags", size=(FULL, 2.35), kind="drawing",
        alt="Three pairs of bags on scales. With 1 coin each: 2 g and 5 g. With 5 coins each: 10 g and 25 g. With 10 coins each: 20 g and 50 g. Under each pair: difference 3, 15 and 30 g, ratio 2.5 each time.")
def pairs(c):
    page(c, FULL, 2.35)
    for k, n in enumerate((1, 5, 10)):
        x = 2.25 + 4.5 * k
        for u, m, colour, w in ((x - 1.05, A, ONE, 0.7), (x + 1.05, B, TWO, 1.0)):
            top = pocket_scale(c, u, 1.75, f"{n * m} g", 1.9)
            glass_bag(c, u, top, 1.4, 2.3, colour)
            pile(c, u, top + 0.05, n, w, 0.15 if colour == ONE else 0.2, colour)
        c.text((x, 5.45), f"{n} coin{'s' if n > 1 else ''} in each bag")
        c.text((x, 1.2), f"difference {n * (B - A)} g", color="mutedtext")
        c.label((x, 0.6), rf"\text{{ratio }}{n * B}/{n * A} = 2.5", pos="center", color=MARK)
        assert n * B / (n * A) == 2.5
