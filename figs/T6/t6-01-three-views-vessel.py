"""T6, Chapter 1, opening. A stirred tank in three views."""

from _t6 import page, panel, words
from _t6_01 import FULL, crowd, figure, key
from _vessels import tank

H = 2.85


@figure("t6-01-three-views-vessel", size=(FULL, H), kind="three-views",
        alt="Three views of a stirred tank. What you see: a pot with a stirrer, a stream comes in at the top and one leaves at the side. What the molecules do: ten A and twenty B are spread evenly, in the pot and in the outlet. What the symbols say: what comes in minus what goes out minus what reacts is zero.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.1, "What you see")
    tank(c, 2.2, 1.9, w=2.0, h=2.3, reach=0.7)
    words(c, 2.25, 0.55, ["A stream comes,", "a stream goes."])
    panel(c, 4.55, 0.1, 8.95, 7.1, "What the molecules do")
    crowd(c, (4.85, 2.0, 7.55, 5.9), 10, 20, r=0.13)
    c.path([(7.75, 5.9), (7.75, 4.9)], width=2.0)
    c.path([(4.75, 5.9), (4.75, 1.9), (7.75, 1.9), (7.75, 4.5)], width=2.0)
    c.arrow((7.85, 4.7), (8.75, 4.7), width=1.3)
    key(c, 7.98, 3.4, r=0.13)
    words(c, 6.75, 0.55, ["Inside is the same", "as in the outlet."])
    panel(c, 9.1, 0.1, 13.35, 7.1, "What the symbols say")
    words(c, 11.2, 4.8, r"$\dot V c_0 - \dot V c - r V = 0$")
    words(c, 11.2, 3.7, ["in, out, used up"], colour="mutedtext")
    words(c, 11.2, 0.55, ["Nothing piles up", "in a steady pot."])
