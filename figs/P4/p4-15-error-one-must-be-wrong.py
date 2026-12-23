"""P4, Chapter 15, fig:clo-error-one-wrong. Two reports on a scale, and two pieces of one line."""

from _p4_15 import FULL, NEW, OLD, card, frame, math, page, share, tint

from chb.figlib import figure


@figure("p4-15-error-one-must-be-wrong",
        size=(FULL, 2.2),
        aspect="auto",
        kind="drawing",
        alt="Two pictures. Left, crossed out: a pair of scales with the reports 2019 and 2025, as if one had to go down. Right: one"
        " bent line; a piece of it on the climbing part and a piece on the flat part are drawn thick, and between them is a gap"
        " with a question mark.")
def error_one_must_be_wrong(c):
    page(c, FULL, 2.2)
    card(c, 0.1, 0.15, 5.6, 5.4, OLD, tint(OLD, 0.96))
    c.path([(1.3, 3.2), (4.4, 3.9)], width=1.6)
    c.path([(2.85, 3.55), (2.85, 1.2)], width=1.4)
    c.segment((2.2, 1.2), (3.5, 1.2), width=1.6)
    for x, y, w in ((1.3, 3.2, "2019"), (4.4, 3.9, "2025")):
        c.segment((x, y), (x, y - 0.45), color="muted", width=0.8)
        card(c, x - 0.62, y - 1.15, x + 0.62, y - 0.45, "muted", "white")
        c.text((x, y - 0.8), w, pos="center")
    c.text((2.85, 4.9), "one must be wrong", pos="center", color=OLD)
    c.text((2.85, 0.6), "the wrong question", pos="center", color="muted")
    card(c, 6.0, 0.15, 13.36, 5.4, NEW, tint(NEW, 0.97))
    c.text((9.7, 4.9), "where did each of them stand?", pos="center", color=NEW)
    f = frame(c, (-2, 2), (-2, 0.4), (6.9, 1.1, 12.7, 4.3))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.15)

    def law(u):
        return u + math.log10(share(10**u))

    f.curve(law, -2, 2, color="muted", width=0.9, dash="dashed")
    f.curve(law, -1.8, -0.8, color=NEW, width=3.0)
    f.curve(law, 0.9, 1.9, color=OLD, width=3.0)
    c.text(f(0.05, law(0)) - (0, 0.5), "?", pos="right", gap=2)
    c.text(f(-1.15, -1.75), "a law of slope 1", pos="right", gap=0, color=NEW)
    c.text(f(1.95, 0.25), "a flat law", pos="left", gap=0, color=OLD)
    c.text((9.8, 0.6), "peroxide", pos="center", color="muted")
