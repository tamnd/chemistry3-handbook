"""Q1, Chapter 8, fig:hli-check-parting. Three problems with balls and springs."""

from _q1_08 import GREY, INK, NEXT, PLUS, PUSH, page, pl, text, tint

from chb.figlib import figure

H = 2.2


def wall(c, x0, x1, y0, y1):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=GREY, fill=tint(GREY, 0.75), width=0.7)


def ball(c, x, y, r=0.33):
    c.circle((x, y), r, n=60, color=PLUS, fill=tint(PLUS, 0.6), width=1.1)


@figure("q1-08-check-parting", size=(NEXT, H), kind="drawing",
        alt="A: two balls, and each one is held by a spring to its own wall. B: the same two balls with a third spring between them. C: one ball with one spring to a wall at the left and another spring to a wall at the back.")
def parting(c):
    page(c, NEXT, H)
    for k, x0 in enumerate((0.2, 4.95)):
        y = 3.1
        wall(c, x0, x0 + 0.22, y - 0.9, y + 0.9)
        wall(c, x0 + 3.88, x0 + 4.1, y - 0.9, y + 0.9)
        a, b = x0 + 1.4, x0 + 2.7
        pl.spring(c, (x0 + 0.22, y), (a - 0.3, y), coils=5, width=0.28)
        pl.spring(c, (b + 0.3, y), (x0 + 3.88, y), coils=5, width=0.28)
        if k:
            pl.spring(c, (a + 0.3, y), (b - 0.3, y), coils=4, width=0.28, color=PUSH)
        ball(c, a, y)
        ball(c, b, y)
        text(c, x0 + 2.05, 0.6, "AB"[k], INK, size="")
    # C: a floor in perspective, with a wall at the left and one at the back
    x0, x1 = 9.55, 12.95
    s = 1.35
    c.path([(x0, 1.45), (x1 - s, 1.45), (x1, 3.55), (x0 + s, 3.55)], closed=True, color=GREY, fill=tint(GREY, 0.92), width=0.6)
    c.path([(x0, 1.45), (x0 + s, 3.55), (x0 + s, 4.75), (x0, 2.65)], closed=True, color=GREY, fill=tint(GREY, 0.75), width=0.7)
    c.path([(x0 + s, 3.55), (x1, 3.55), (x1, 4.75), (x0 + s, 4.75)], closed=True, color=GREY, fill=tint(GREY, 0.66), width=0.7)
    p = (11.6, 2.35)
    pl.spring(c, (10.12, 2.35), (p[0] - 0.3, p[1]), coils=5, width=0.28)
    pl.spring(c, (p[0] + 0.17, p[1] + 0.25), (p[0] + 1.0, 3.9), coils=5, width=0.28)
    ball(c, *p)
    text(c, 11.25, 0.6, "C", INK, size="")
