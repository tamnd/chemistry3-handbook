"""P6, Chapter 8, fig:qui-helium. A valley of argon and one of helium with their lowest levels. A sketch."""

from _p6_08 import FULL, GREY, MANY, SMALL, WAY, ball, log, page, places, sqrt, valley, words

from chb.figlib import figure


@figure("p6-08-helium-stays-liquid", size=(FULL, 3.1), kind="energy-profile",
        alt="Left: a tall valley of argon with a lowest level close to its bottom, and below it a small crystal of nine atoms in rows. Right:"
        " a shallow valley of helium whose lowest level lies high up between the walls, and below it nine atoms without an order.")
def f(c):
    page(c, FULL, 3.1)
    for x, deep, e, name, color in ((1.7, 3.6, 0.05, "argon", WAY), (8.2, 1.15, 0.62, "helium", MANY)):
        y, wide = 3.75, 1.35
        words(c, x + 1.0, 7.45, name, color=color)
        valley(c, x, y, wide, deep, right=2.4, left=0.66 if deep > 2 else 0.95)
        a, b = x - wide * log(1 + sqrt(e)), x - wide * log(1 - sqrt(e))
        c.segment((a, y + deep * e), (b, y + deep * e), color=color, width=2.4)
        c.segment((x - 1.0, y), (x + 3.4, y), color=GREY, width=0.6, dash="dashed")
    words(c, 3.0, 4.15, "lowest level", pos="right", size=SMALL, color=WAY)
    words(c, 10.5, 4.25, "lowest level", pos="right", size=SMALL, color=MANY)
    for i in range(3):
        for j in range(3):
            ball(c, 2.15 + 0.52 * i, 1.35 + 0.52 * j, r=0.2, color=WAY)
    words(c, 2.65, 0.6, "a crystal", color=WAY)
    for px, py in places(4, 9, 8.2, 1.25, 10.3, 2.6, 0.46):
        ball(c, px, py, r=0.2, color=MANY, light=True)
    words(c, 9.2, 0.6, "a liquid, down to 0 K", color=MANY)
    words(c, 13.2, 7.45, "a sketch", pos="left", size=SMALL, color=GREY)
