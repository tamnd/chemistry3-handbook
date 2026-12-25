"""P5, Chapter 3, fig:rgd-wrong-line. The wrong picture, a line at each level, beside the right one, a line for each step."""

from _p5_03 import FULL, GREY, RIGHT, TURN, WRONG, figure, page, say, says

from _p5 import cross, hook

H = 2.6
S = 3.6 / 20
KINDS = ("solid", "dashed", "dotted", "dash dot")


@figure("p5-03-wrong-line-at-each-level", size=(FULL, H), kind="energy-profile",
        alt="Left, crossed out: five levels with growing distances, and level dashed lines lead to five teeth with the same growing distances. Right: the same five levels with four arrows between them, and four teeth with equal distances.")
def draw(c):
    page(c, FULL, H)
    y0 = 1.5
    for x, good in ((0.6, False), (7.5, True)):
        for j in range(5):
            y = y0 + j * (j + 1) * S
            c.segment((x, y), (x + 1.7, y), width=1.6)
            if not good:
                c.segment((x + 1.8, y), (x + 3.0, y), color=GREY, width=0.8, dash="dotted")
                c.segment((x + 3.1, y), (x + 4.4, y), color=WRONG, width=1.8)
            elif j:
                c.arrow((x + 0.3 * j + 0.1, y0 + (j - 1) * j * S), (x + 0.3 * j + 0.1, y), color=TURN, width=1.3, dash=KINDS[j - 1])
                c.segment((x + 3.1, y0 + 2 * j * S), (x + 4.4, y0 + 2 * j * S), color=TURN, width=1.8, dash=KINDS[j - 1])
        say(c, x + 0.85, 1.05, "levels", pos="center", color="mutedtext")
        say(c, x + 3.75, 1.05, "lines", pos="center", color="mutedtext")
        say(c, x + 1.0, 5.85, "a line for each step" if good else "a line at each level", color=RIGHT if good else WRONG, size="normalsize")
    cross(c, 0.95, 5.85, 0.2)
    hook(c, 7.85, 5.85, 0.2)
    c.segment((6.4, 0.9), (6.4, 5.9), color="light", width=0.8)
    c.arrow((13.0, y0), (13.0, y0 + 3.6), width=0.9)
    say(c, 13.3, y0 + 3.9, "more energy", pos="left", color="mutedtext", size="footnotesize")
    says(c, 0.6, 0.35, "drawn", pos="right")
