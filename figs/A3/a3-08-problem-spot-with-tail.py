"""A3, Chapter 8, fig:ppr-comet. Three amounts of one substance, the largest with a tail."""

from _a3_08 import FIRST, PENCIL, WATER, field, model, oval, page, tint, words

from chb.figlib import FULL, figure

H = 2.8


@figure("a3-08-problem-spot-with-tail", size=(FULL, H), kind="drawing",
        alt="A plate with three lanes, with the amounts 1, 3 and 30. The spots of 1 and 3 are round and stand at 0.40. The spot of 30 is a comet: its dark round "
            "head is at 0.62, and a pale tail reaches down to 0.40.")
def comet(c):
    page(c, FULL, H)
    x0, x1 = 2.2, 11.2
    at = lambda mm: 1.35 + 0.077 * mm
    field(c, x0, at(-7), x1, at(60), tint(WATER, 0.86))
    c.polygon([(x0, at(-7)), (x1, at(-7)), (x1, at(68)), (x0, at(68))], color="ink", width=1.0)
    for mm in (0, 60):
        c.segment((x0, at(mm)), (x1, at(mm)), color=PENCIL, width=1.1)
    for x, t, r, k in ((3.9, "amount 1", 0.24, 0.6), (6.7, "amount 3", 0.3, 0.35)):
        oval(c, x, at(24), r, r * 0.9, FIRST, k)
        words(c, x, 0.4, t)
    x, n = 9.5, 14
    for k in range(n):
        v = 24 + 13.2 * k / (n - 1)
        oval(c, x, at(v), 0.17 + 0.24 * (k / (n - 1)) ** 1.3, 0.2 + 0.13 * k / (n - 1), FIRST, 0.8 - 0.72 * k / (n - 1), edge=False)
    words(c, x, 0.4, "amount 30")
    for mm, t in ((0, "0"), (24, "0.40"), (37.2, "0.62"), (60, "1")):
        words(c, x1 + 0.2, at(mm), t, "mutedtext", "right")
    model(c, 13.3, 6.85)
