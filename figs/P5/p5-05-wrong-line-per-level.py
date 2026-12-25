"""P5, Chapter 5, fig:hcl-wrong-level. Left the wrong picture, one level for each line, right two ladders."""

from _p5_05 import FULL, GREY, P_COLOUR, R_COLOUR, STATE0, STATE1, WRONG, cross, figure, jump, ladder, page, say, says

H = 3.0


@figure("p5-05-wrong-line-per-level", size=(FULL, H), kind="energy-profile",
        alt="Left, crossed out: a spectrum with two lines, and from each line a dotted way to one level of its own. Right: two rungs J = 0 and J = 1 in the lower ladder and two in the upper one, with two arrows, P(1) from 1 down to 0 and R(0) from 0 up to 1. Below the arrows stand the two lines.")
def draw(c):
    page(c, FULL, H)
    say(c, 0.4, 7.0, "one line, one level?", color=WRONG)
    for x, y in ((1.7, 5.7), (3.3, 4.6)):
        c.segment((0.9, y), (4.3, y), color=GREY, width=1.6)
        c.segment((x, 2.6), (x, y), color="muted", width=0.9, dash="dotted")
        c.segment((x, 1.2), (x, 2.5), width=2.0)
    c.arrow((0.6, 1.2), (4.7, 1.2), width=0.8)
    cross(c, 2.5, 3.7, 0.75, width=2.6)
    say(c, 6.4, 7.0, "one line, two rungs")
    low = ladder(c, 7.4, 11.7, 3.1, 0.35, range(2), STATE0)
    up = ladder(c, 7.4, 11.7, 5.6, 0.35, range(2), STATE1)
    say(c, 7.25, 3.45, "$v = 0$", pos="left", color=STATE0)
    say(c, 7.25, 5.95, "$v = 1$", pos="left", color=STATE1)
    for x, letter, j, colour in ((8.5, "P", 1, P_COLOUR), (10.5, "R", 0, R_COLOUR)):
        jump(c, x, low(j), up(1 - j), letter)
        say(c, x + 0.12, 4.7, f"{letter}({j})", color=colour)
        c.segment((x, 1.2), (x, 2.5), color=colour, width=2.0, dash="solid" if letter == "R" else "densely dashed")
    c.arrow((7.2, 1.2), (12.2, 1.2), width=0.8)
    say(c, 12.2, 0.8, "place", pos="left", color="mutedtext")
    say(c, 4.7, 0.8, "place", pos="left", color="mutedtext")
    says(c, 13.3, 0.3, "drawn")
