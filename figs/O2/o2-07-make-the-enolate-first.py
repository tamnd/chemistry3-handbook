"""O2, Chapter 7, fig:ald-enolate-first. A time line: first all of the giver becomes an enolate, then the taker comes in."""

from _o2_07 import FULL, GIVE, TAKE, figure, page, panel, say, tint

H = 2.15
SPOTS = [(-0.95, 0.75), (0.0, 0.95), (0.95, 0.7), (-0.8, -0.35), (0.2, -0.1), (1.0, -0.45)]


@figure("o2-07-make-the-enolate-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four fields on a line of time. 1: six pale orange balls, the giver. A base comes in. 2: the same six balls are full orange with a minus sign, only enolate. The taker comes in. 3: six blue balls stand beside the six orange ones. 4: six pairs, each with one orange and one blue ball: one product.")
def line(c):
    page(c, FULL, H)
    wide = 3.05
    for k, words in enumerate(("the giver", "only enolate", "the taker is here", "one product")):
        x = 0.05 + 3.437 * k
        panel(c, x, 1.55, x + wide, 5.4)
        m = x + wide / 2
        say(c, m, 1.9, words, "mutedtext")
        for j, (u, v) in enumerate(SPOTS):
            p = (m + u, 3.65 + v)
            if k == 3:
                c.segment((p[0] - 0.2, p[1]), (p[0] + 0.2, p[1]), color="ink", width=2.8)
                ball(c, (p[0] - 0.2, p[1]), TAKE)
                ball(c, (p[0] + 0.2, p[1]), GIVE)
            elif k == 2:
                p = (m + 0.85 * u, p[1])
                ball(c, (p[0] - 0.02, p[1] + 0.12), GIVE, True)
                ball(c, (p[0] + (0.32 if j % 2 else -0.3), p[1] - 0.38), TAKE)
            else:
                ball(c, p, GIVE, k == 1, pale=k == 0)
    c.path([(0.1, 0.95), (13.35, 0.95)], color="ink", width=1.0, arrow="->")
    say(c, 13.3, 0.6, "time", "mutedtext", "left")
    for x, words, colour in ((3.27, "first the base", "ink"), (6.7, "then the taker", TAKE)):
        c.path([(x, 0.95), (x, 3.3)], color=colour, width=1.1, arrow="->")
        say(c, x, 0.5, words, colour)


def ball(c, p, colour, minus=False, pale=False):
    c.circle(p, 0.19, color=colour, width=0.9, fill=tint(colour, 0.85) if pale else colour)
    if minus:
        c.segment((p[0] - 0.09, p[1]), (p[0] + 0.09, p[1]), color="white", width=1.4)
