"""P5, Chapter 14, fig:unk-round. The way of one round of the game."""

from _p5_14 import BLUE, FULL, GREY, RIGHT, box, figure, link, page, say

H = 2.5


@figure("p5-14-lab-order-of-the-game", size=(FULL, H), kind="map",
        alt="Boxes with arrows. Draw a card and hide it, ask one question, answer yes or no, turn down the cards that do not fit. If more than one card is left, back to the question. If one is left, say the name and two witnesses.")
def draw(c):
    page(c, FULL, H)
    a = box(c, 2.0, 5.2, 3.5, 1.2, ["one player draws", "and hides a card"], GREY)
    b = box(c, 6.7, 5.2, 3.5, 1.2, ["the other one asks", "one question"], BLUE)
    d = box(c, 11.4, 5.2, 3.5, 1.2, ["the answer is only", "yes or no"], GREY)
    e = box(c, 11.4, 1.5, 3.5, 1.2, ["turn down all cards", "that do not fit"], BLUE)
    g = box(c, 4.0, 1.5, 4.4, 1.2, ["the name, and two", "witnesses for it"], RIGHT, strong=True)
    link(c, a, b)
    link(c, b, d)
    link(c, d, e)
    link(c, e, g, "one card is left", side=-1)
    c.arrow((9.7, 2.15), (7.4, 4.55), width=0.9)
    say(c, 8.3, 3.3, "more than one", pos="left", color="mutedtext")
