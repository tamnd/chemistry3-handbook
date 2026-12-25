"""P5, Chapter 5, fig:hcl-all-arrows. The first arrows of both branches between two ladders."""

from _p5_05 import FULL, P_COLOUR, R_COLOUR, STATE0, STATE1, figure, jump, ladder, page, say, says

H = 3.55


@figure("p5-05-two-ladders-all-arrows", size=(FULL, H), kind="energy-profile",
        alt="Two ladders of turning levels with growing distances, one above the other, with J = 0 to 4. On the left four dashed arrows P(4) to P(1), each to a level with J smaller by one. On the right four solid arrows R(0) to R(3), each to a level with J larger by one. In the middle there is no arrow.")
def draw(c):
    page(c, FULL, H)
    low = ladder(c, 1.3, 11.7, 0.85, 0.125, range(5), STATE0)
    up = ladder(c, 1.3, 11.7, 5.05, 0.1215, range(5), STATE1)
    say(c, 1.15, low(2), "$v = 0$", pos="left", color=STATE0)
    say(c, 1.15, up(2), "$v = 1$", pos="left", color=STATE1)
    for k, j in enumerate((4, 3, 2, 1)):
        jump(c, 2.0 + 1.05 * k, low(j), up(j - 1), "P")
        say(c, 2.08 + 1.05 * k, 4.2, f"P({j})", color=P_COLOUR)
    for k, j in enumerate((0, 1, 2, 3)):
        jump(c, 7.75 + 1.05 * k, low(j), up(j + 1), "R")
        say(c, 7.83 + 1.05 * k, 4.2, f"R({j})", color=R_COLOUR)
    for x, words, colour in ((3.6, "P branch: one turn less", P_COLOUR), (9.35, "R branch: one turn more", R_COLOUR)):
        say(c, x, 8.35, words, pos="center", color=colour)
    c.arrow((0.3, 1.0), (0.3, 7.2), color="muted", width=0.9)
    say(c, 0.15, 7.55, "energy", color="mutedtext", size="footnotesize")
    says(c, 13.3, 0.22, "drawn, the gap much too small")
