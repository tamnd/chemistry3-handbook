"""O1, Chapter 12, fig:rad-summary. The chain on one page: start, turn, end, and the one who gives a hydrogen atom and rests."""

from _o1_12 import CL, IN, RIGHT, arc, bubble, page, tint, words

from chb.figlib import FULL, figure

H = 3.0
P, R = (6.7, 5.15), 1.35


@figure("o1-12-summary-chain", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle a wheel, the turn, with two radicals X and R: one radical takes a partner from a molecule and leaves another radical. Left, the start: light or warmth "
            "breaks the weakest bond, and two radicals are there. Right, the end: two radicals meet and make one bond. Below, the rescue: "
            "an antioxidant gives a hydrogen atom, and a quiet radical is left.")
def summary_chain(c):
    page(c, FULL, H)
    arc(c, P, R, 62, -58, "accent", 2.0)
    arc(c, P, R, -118, -238, "accent", 2.0)
    for y, t, colour in ((P[1] - R, r"\mathrm{X}\,{\bullet}", CL), (P[1] + R, r"\mathrm{R}\,{\bullet}", IN)):
        c.rounded_rect(P[0] - 0.62, y - 0.34, P[0] + 0.62, y + 0.34, 0.12, fill=tint(colour, 0.8), color=colour, width=0.9)
        c.label((P[0], y), t, pos="center")
    words(c, P[0], P[1] + 0.22, "the turn:", "accent")
    words(c, P[0], P[1] - 0.25, "1 to 1")
    for s, into, out in ((-1, r"\mathrm{R{-}H}", r"\mathrm{H{-}X}"), (1, r"\mathrm{X_2}", r"\mathrm{R{-}X}")):
        x = P[0] + s * R
        for k, what, comes in ((s, into, True), (-s, out, False)):
            a, b = (x + s * 0.62, P[1] + 0.62 * k), (x + s * 0.1, P[1] + 0.36 * k)
            c.path([a, b] if comes else [b, a], color="muted", width=0.9, arrow="->")
            c.label((x + s * 0.66, P[1] + 0.62 * k), what, pos="right" if s == 1 else "left")
    words(c, 1.9, 5.0, "the start: 0 to 2", "accent")
    bubble(c, 0.2, 3.0, 3.6, 4.65, ("light or warmth", "breaks the", "weakest bond"), "#7C3AED")
    c.path([(3.7, P[1] - R), (P[0] - 0.72, P[1] - R)], color="ink", width=1.0, arrow="->")
    words(c, 11.45, 5.0, "the end: 2 to 0", "accent")
    bubble(c, 9.85, 3.0, 13.05, 4.65, ("two radicals", "meet and make", "one bond"), "#64748B")
    c.path([(P[0] + 0.72, P[1] - R), (9.75, P[1] - R)], color="ink", width=1.0, arrow="->")
    bubble(c, 1.6, 0.25, 11.8, 1.75, ("the rescue: an antioxidant gives a hydrogen atom,", "and the radical that is left is quiet and rests"), RIGHT, line=0.5)
    c.path([(P[0], P[1] - R - 0.42), (P[0], 1.85)], color=RIGHT, width=1.2, arrow="->")
