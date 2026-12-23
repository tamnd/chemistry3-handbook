"""P4, Chapter 14, fig:osc-one-makes-two. The step A + B gives 2 B."""

from _p4_14 import FORMED, FORWARD, USED, WIDE, ball, page

from chb.figlib import figure


@figure("p4-14-one-makes-two", size=(WIDE, 1.55), kind="mechanism",
        alt="A ball A and a ball B meet, and two balls B come out. A bent arrow leads from the two balls B back to the place where B goes in.")
def step(c):
    page(c, WIDE, 1.55)
    y = 1.3
    ball(c, 2.0, y, "\\mathrm{A}", USED, 0.42)
    c.label((2.85, y), "+", pos="center")
    ball(c, 3.7, y, "\\mathrm{B}", FORMED, 0.42)
    c.path([(4.75, y), (6.2, y)], width=1.4, arrow="->", color=FORWARD)
    ball(c, 7.2, y, "\\mathrm{B}", FORMED, 0.42)
    ball(c, 8.15, y, "\\mathrm{B}", FORMED, 0.42)
    c.path([(7.7, y + 0.6), (7.2, y + 1.35), (5.7, y + 1.65), (4.3, y + 1.35), (3.8, y + 0.62)], color=FORMED, width=1.1, arrow="->", smooth=True)
    c.text((5.7, y + 2.05), "goes in again", pos="center", color=FORMED)
