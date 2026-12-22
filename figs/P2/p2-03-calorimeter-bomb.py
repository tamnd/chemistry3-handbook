"""P2, Chapter 3, fig:hea-calorimeter-bomb. The parts of a bomb calorimeter as the paper of Jessup (1942) names them."""

from _p2_03 import HEAT_OUT, RED, WATER

from chb.figlib import BACK, FULL, figure, tint


@figure("p2-03-calorimeter-bomb", size=(FULL, 3.0), kind="apparatus",
        alt="A section of a bomb calorimeter. In the middle a closed steel vessel holds a small dish with the sample, in "
            "oxygen under pressure, with two wires that reach the sample. The vessel stands in a pot of water with a "
            "stirrer and a thermometer. Around the pot there is a gap with air and then a jacket of constant temperature.")
def bomb(c):
    c.view(-10.5, 15.5, -0.5, 14.5)
    # the jacket, the air gap and the pot with water
    c.path([(-7, 12), (-7, 0), (7, 0), (7, 12)], closed=True, width=0.8, fill=tint("muted", 0.72), layer=BACK)
    c.path([(-5.7, 10.9), (-5.7, 1.1), (5.7, 1.1), (5.7, 10.9)], closed=True, width=0.7, fill="white", layer=BACK)
    c.path([(-4.8, 1.9), (4.8, 1.9), (4.8, 9.4), (-4.8, 9.4)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    c.path([(-4.8, 10.2), (-4.8, 1.9), (4.8, 1.9), (4.8, 10.2)], closed=True, width=1.0)
    c.segment((-4.8, 9.4), (4.8, 9.4), color=WATER, width=0.7)
    # the bomb
    c.rounded_rect(-2.0, 2.7, 2.0, 8.0, 0.6, width=0.8, fill="muted")
    c.rounded_rect(-1.55, 3.15, 1.55, 7.2, 0.4, width=0.6, fill="white")
    for x in (-0.7, 0.7):
        c.segment((x, 13.3), (x, 4.9), width=0.9)
    c.path([(-0.7, 4.9), (-0.25, 4.45), (0.25, 4.45), (0.7, 4.9)], width=0.7)
    c.path([(-0.8, 4.5), (-0.6, 3.8), (0.6, 3.8), (0.8, 4.5)], width=1.0)
    c.path([(-0.6, 3.85), (0.6, 3.85), (0.5, 4.3), (-0.5, 4.3)], closed=True, color=None, fill=HEAT_OUT)
    # the stirrer and the thermometer
    c.segment((-3.4, 13.3), (-3.4, 3.4), width=0.9)
    c.path([(-4.1, 3.1), (-2.7, 3.7)], width=1.8)
    c.path([(-4.1, 3.7), (-2.7, 3.1)], width=1.8)
    c.path([(3.2, 4.4), (3.6, 4.4), (3.6, 13.3), (3.2, 13.3)], closed=True, width=0.6, fill="white")
    c.segment((3.4, 4.2), (3.4, 11.5), color=RED, width=1.2)
    c.circle((3.4, 4.2), 0.32, width=0.6, fill=RED)
    for y, p, words in ((12.9, (3.65, 12.9), "thermometer"), (10.6, (6.4, 10.6), "jacket, constant temperature"),
                        (8.6, (5.25, 8.6), "gap with air"), (6.6, (4.3, 6.6), "water, weighed"),
                        (4.8, (1.0, 5.6), "oxygen, about 30 atm"), (2.6, (0.4, 4.05), "sample")):
        c.segment((7.8, y), p, color="ink", width=0.45)
        c.text((7.8, y), words, pos="right", gap=2)
    c.text((-3.4, 13.3), "stirrer", pos="above", gap=2)
    c.text((0, 13.3), "wires", pos="above", gap=2)
    c.segment((-7.6, 6.2), (-1.8, 6.2), color="ink", width=0.45)
    c.text((-7.6, 6.2), "the bomb", pos="left", gap=2)
