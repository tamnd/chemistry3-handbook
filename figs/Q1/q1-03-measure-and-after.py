"""Q1, Chapter 3, fig:ope-measure-and-after. A sum of two levels, a measurement of the energy with two possible results, and the level that is left."""

from _q1_03 import GREY, INK, KINETIC, REAL, SQUARE, W95, blend, cloud, hard, math, page, square, swing, text, tint

from chb.figlib import figure

H = 2.5


@figure("q1-03-measure-and-after", size=(W95, H), kind="drawing",
        alt="Left: a box with a sum of two levels, whose cloud stands in the left half, with a pale cloud in the right half and an arrow to and fro. Middle: a dial for the energy with two marks. Two arrows go on to the right. "
            "The upper one, 1.504 electronvolts, leads to level 2 with two equal hills. The lower one, 0.376 electronvolts, leads to level 1 with one hill in the middle.")
def after(c):
    page(c, W95, H)
    x0, x1 = 0.35, 3.75
    text(c, 2.05, 5.7, "before", INK)
    hard(c, x0, x1, 1.75, 4.65)
    cloud(c, swing(math.pi), x0, x1, 1.75, 0.8, color=blend(SQUARE, "#FFFFFF", 0.5), width=0.9, k=0.75)
    cloud(c, swing(0), x0, x1, 1.75, 0.8)
    c.arrow((1.1, 5.0), (3.0, 5.0), color=SQUARE, width=1.2, both=True)
    text(c, 2.05, 1.25, "the cloud swings", SQUARE)
    text(c, 6.2, 5.7, "measure the energy", INK)
    c.circle((6.2, 3.2), 0.85, n=60, color=INK, fill=tint(GREY, 0.9), width=1.1)
    for a, col in ((40, KINETIC), (-40, REAL)):
        t = math.radians(a)
        c.segment((6.2 + 0.6 * math.cos(t), 3.2 + 0.6 * math.sin(t)), (6.2 + 0.82 * math.cos(t), 3.2 + 0.82 * math.sin(t)), color=col, width=2.2)
    text(c, 6.05, 3.2, "$E$ ?", INK)
    c.arrow((4.1, 3.2), (5.2, 3.2), color=GREY, width=1.2)
    text(c, 10.9, 5.7, "after", INK)
    for j, low, col, words, y in ((2, 3.5, KINETIC, "1.504 eV", 4.45), (1, 0.95, REAL, "0.376 eV", 1.95)):
        c.arrow((7.05, 3.2 + (0.35 if j == 2 else -0.35)), (8.95, y), color=col, width=1.3)
        text(c, 7.75, y + (0.2 if j == 2 else -0.25), words, col)
        hard(c, 9.4, 12.4, low, low + 1.75, w=0.13)
        cloud(c, square(j), 9.4, 12.4, low, 0.72)
    text(c, 10.9, 3.1, "level 2, at rest", KINETIC)
    text(c, 10.9, 0.45, "level 1, at rest", REAL)
