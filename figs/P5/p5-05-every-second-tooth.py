"""P5, Chapter 5, fig:hcl-second-tooth. The turning levels of carbon dioxide, every second one of which does not exist."""

from _p5_05 import FULL, STATE0, STATE1, P_COLOUR, R_COLOUR, cross, figure, jump, ladder, page, say, says

H = 3.4


@figure("p5-05-every-second-tooth", size=(FULL, H), kind="energy-profile",
        alt="Two ladders. In the lower one the levels J = 0, 2 and 4 are drawn, and 1 and 3 are dotted and crossed out. In the upper one the levels 1, 3 and 5 are drawn, and 0, 2 and 4 are crossed out. Dashed arrows P(2) and P(4), solid arrows R(0), R(2) and R(4).")
def draw(c):
    page(c, FULL, H)
    low = ladder(c, 1.6, 11.4, 1.0, 0.105, range(5), STATE0, names="", gone=(1, 3))
    up = ladder(c, 1.6, 11.4, 5.0, 0.105, range(6), STATE1, names="", gone=(0, 2, 4))
    for y, js, gone in ((low, range(5), (1, 3)), (up, range(6), (0, 2, 4))):
        for j in js:
            say(c, 11.75, y(j) + {0: -0.1, 1: 0.05}.get(j, 0), f"$J = {j}$", color="mutedtext" if j in gone else "ink")
            if j in gone:
                cross(c, 11.55, y(j), 0.09, width=1.2)
    say(c, 1.45, low(2), "before", pos="left", color=STATE0)
    say(c, 1.45, up(3), "after", pos="left", color=STATE1)
    for x, letter, j in ((2.4, "P", 4), (4.0, "P", 2), (6.2, "R", 0), (7.8, "R", 2), (9.4, "R", 4)):
        jump(c, x, low(j), up(j - 1 if letter == "P" else j + 1), letter)
        say(c, x + 0.1, 4.2, f"{letter}({j})", color=P_COLOUR if letter == "P" else R_COLOUR)
    says(c, 13.3, 0.35, "drawn, not to scale")
