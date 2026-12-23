"""O1, Chapter 10, fig:alk-margarine. A bent chain, a straight chain with a double bond left in it, and two dates."""

import math

from _o1_10 import GREY, HIGH, LOW, page, tint, words

from chb.figlib import FULL, figure

H = 2.9


def chain(c, x, y, kinds, unit=0.36, colour="ink", start=30):
    """A zigzag chain. kinds has one letter for a bond: s single, e double in the E form, z double in the Z form."""
    at, a, side = [(x, y)], start, -1
    pts = []
    for k in kinds:
        q = (at[-1][0] + unit * math.cos(math.radians(a)), at[-1][1] + unit * math.sin(math.radians(a)))
        pts.append((at[-1], q, k, a))
        at.append(q)
        if k == "z":
            side = -side                                  # the chain goes on at the same side of the double bond
        a += 60 * side
        side = -side
    for p, q, k, b in pts:
        c.segment(p, q, color=colour, width=1.0)
        if k != "s":
            n = (-0.08 * math.sin(math.radians(b)), 0.08 * math.cos(math.radians(b)))
            c.segment((p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), color=HIGH, width=1.3)
    return at


@figure("o1-10-margarine-story", size=(FULL, H), kind="drawing",
        alt="Above, left: a drop of oil and a chain that is bent at a Z double bond. An arrow with the word hydrogen leads to a block of fat with two chains: one "
            "without a double bond and one that is straight although it has a double bond, the E form. Below, two dates: 2015, no longer "
            "recognised as safe in food, and 1 January 2021, the last date for the makers.")
def story(c):
    page(c, FULL, H)
    chain(c, 1.35, 5.95, "ssssssszsssssss", start=30)
    words(c, 1.9, 5.2, "oil: bent at the", GREY)
    words(c, 1.9, 4.78, r"\textit{Z} double bond", GREY)
    c.path([(0.55, 6.35), (0.4, 6.02), (0.31, 5.8), (0.33, 5.6), (0.42, 5.47), (0.55, 5.42), (0.68, 5.47), (0.77, 5.6), (0.79, 5.8), (0.7, 6.02)], color=HIGH, width=0.8, closed=True, fill=tint("#F5C518", 0.3))
    c.path([(5.55, 5.3), (7.35, 5.3)], width=0.9, arrow="->")
    words(c, 6.45, 5.65, "hydrogen, metal")
    words(c, 6.45, 4.95, "stopped half way", GREY)
    c.rounded_rect(7.75, 5.55, 8.35, 6.05, 0.05, color=HIGH, width=0.8, fill=tint("#F5C518", 0.55))
    chain(c, 8.75, 5.95, "sssssssssssss")
    words(c, 10.8, 5.5, "straight, no double bond", GREY)
    chain(c, 8.75, 4.45, "sssssssesssss")
    words(c, 10.8, 3.35 + 0.65, r"straight, with an \textit{E} double bond", HIGH)
    words(c, 10.8, 3.35, r"= a \textit{trans} fat", HIGH)
    c.path([(0.6, 1.75), (13.0, 1.75)], width=0.9, arrow="->")
    for x, when, lines in ((3.4, "2015", ["no longer recognised", "as safe in food"]), (9.6, "1 January 2021", ["the last date", "for the makers"])):
        c.circle((x, 1.75), 0.1, fill=LOW, color=LOW, width=0.6)
        words(c, x, 2.2, when, LOW)
        for k, t in enumerate(lines):
            words(c, x, 1.25 - 0.45 * k, t)
