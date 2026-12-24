"""T1, Chapter 5, Section 4, check question. Three loops: two car washes and a gas loop."""

from _t1 import GONE, MASS, ROUND, WATER, arrow, page, tint, words
from _t1_02 import card
from _t1_05 import BACK, NH3, block, joint

from chb.figlib import FULL, figure

H = 3.5


def car(c, x, y):
    c.path([(x - 1.0, y), (x - 1.0, y + 0.35), (x - 0.6, y + 0.42), (x - 0.35, y + 0.78), (x + 0.4, y + 0.78), (x + 0.65, y + 0.42), (x + 1.0, y + 0.35),
            (x + 1.0, y)], closed=True, width=1.1, fill="white")
    for u in (-0.55, 0.55):
        c.circle((x + u, y), 0.18, width=1.1, fill="#9CA3AF")


def wash(c, x0, drain):
    x, y = x0 + 2.15, 4.65
    c.path([(x - 1.25, y + 1.5), (x + 1.25, y + 1.5)], width=2.2, color=ROUND)
    for k in range(7):
        c.segment((x - 1.1 + 0.37 * k, y + 1.4), (x - 1.13 + 0.37 * k, y + 0.95), color=WATER, width=1.0, dash="dashed")
    car(c, x, y)
    b = 2.55
    c.path([(x - 1.1, b - 0.4), (x + 1.1, b - 0.4), (x + 1.1, b + 0.35), (x - 1.1, b + 0.35)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    c.path([(x - 1.1, b + 0.55), (x - 1.1, b - 0.4), (x + 1.1, b - 0.4), (x + 1.1, b + 0.55)], width=1.3)
    words(c, x, b - 0.03, "water")
    arrow(c, [(x, y - 0.3), (x, b + 0.45)], "round")
    arrow(c, [(x + 1.1, b), (x + 1.75, b), (x + 1.75, y + 1.5), (x + 1.25, y + 1.5)], "round")
    arrow(c, [(x0 + 0.25, 7.0), (x - 0.75, y + 0.85)])
    words(c, x0 + 0.25, 7.3, "salt of the street", pos="right", gap=0, colour=MASS)
    if drain:
        arrow(c, [(x - 0.5, b - 0.4), (x - 0.5, 1.45)], "gone", width=0.8)
        words(c, x - 0.35, 1.65, "thin stream", pos="right", gap=0, colour=GONE)
        words(c, x, 0.95, "to the drain", colour=GONE)
    else:
        words(c, x, 1.2, "nothing to the drain", colour="mutedtext")


@figure("t1-05-check-will-it-pile-up", size=(FULL, H), kind="drawing",
        alt="Three panels. A: a car wash catches its water in a basin and sends it over the next car, salt of the street comes in with each car, nothing goes to the drain. B: the same car wash, and a thin stream of the water goes to the drain. C: a loop of hydrogen with a reactor and a box behind it. A little oxygen comes in with the feed and reacts with hydrogen to water, and the water is taken out at the box.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate("ABC"):
        x0 = 0.1 + 4.46 * k
        card(c, x0, 0.3, x0 + 4.3, 8.65)
        words(c, x0 + 0.35, 8.25, name, size="large")
    wash(c, 0.1, False)
    wash(c, 4.56, True)
    x0 = 9.02
    y = 4.65
    joint(c, x0 + 0.8, y)
    block(c, x0 + 1.85, y, "react", 1.05, 0.9)
    block(c, x0 + 3.35, y, "part", 1.05, 0.9)
    arrow(c, [(x0 + 0.1, y), (x0 + 0.63, y)])
    arrow(c, [(x0 + 0.97, y), (x0 + 1.32, y)])
    arrow(c, [(x0 + 2.38, y), (x0 + 2.82, y)])
    arrow(c, [(x0 + 3.35, y + 0.45), (x0 + 3.35, y + 1.35), (x0 + 0.8, y + 1.35), (x0 + 0.8, y + 0.17)], "round")
    words(c, x0 + 2.1, y + 1.65, "hydrogen", colour=ROUND)
    words(c, x0 + 0.25, 7.45, ["hydrogen and", "a little oxygen"], pos="right", gap=0, colour=MASS)
    arrow(c, [(x0 + 0.35, 7.0), (x0 + 0.35, y + 0.12)], width=0.7)
    arrow(c, [(x0 + 3.35, y - 0.45), (x0 + 3.35, y - 1.45)], colour=NH3)
    words(c, x0 + 3.2, y - 1.8, "water", colour=NH3)
    words(c, x0 + 2.15, 1.75, ["in the reactor oxygen", "and hydrogen", "turn into water"], colour="mutedtext")
