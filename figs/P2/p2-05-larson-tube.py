"""P2, Chapter 5, fig:far-larson-tube. The work of Larson and Dodge as a scheme: gas, coil in a salt bath, and the ammonia measured."""

from chb.figlib import BACK, FULL, figure

SALT, STEEL = "#F7DFC8", "#475569"


@figure("p2-05-larson-tube", size=(FULL, 2.4), kind="drawing",
        alt="A scheme from left to right. Two gas mixtures, one with too little ammonia and one with too much, can enter a steel "
            "tube. The tube goes down into a bath of melted salt with a thermometer and lies there in a coil full of catalyst. The "
            "tube comes out of the bath to a box where the ammonia is measured.")
def larson_tube(c):
    c.view(-6.3, 9.4, -0.9, 5.3)
    c.path([(-2, 0), (4, 0), (4, 3.0), (-2, 3.0)], closed=True, color=None, fill=SALT, layer=BACK)
    c.path([(-2, 3.6), (-2, 0), (4, 0), (4, 3.6)], width=1.6)
    c.path([(-3.0, 4.2), (-1.3, 4.2), (-1.3, 2.35)], color=STEEL, width=2.6)
    wave = []
    for i in range(7):
        y = 2.35 - 0.29 * i
        wave += [(-1.3, y), (2.3, y)] if i % 2 == 0 else [(2.3, y), (-1.3, y)]
    c.path([*wave, (2.3, 0.35), (3.1, 0.35), (3.1, 4.2), (5.2, 4.2)], color=STEEL, width=2.6)
    c.segment((0.5, 4.9), (0.5, 2.6), width=2.0, color="#B91C1C")
    c.text((0.5, 4.75), "thermometer", pos="right", gap=6)
    c.path([(5.2, 3.6), (9.2, 3.6), (9.2, 4.8), (5.2, 4.8)], closed=True, width=1.0, fill="#D7E6F5")
    c.text((7.2, 4.2), "ammonia measured", pos="center", gap=0)
    for y, w in ((4.75, "too little ammonia"), (3.55, "too much ammonia")):
        c.text((-3.7, y), w, pos="left", gap=0)
        c.arrow((-3.6, y), (-3.02, 4.2), width=1.1)
    c.text((1.0, 0), "coil with catalyst in melted salt, 325 to 500 °C", pos="below", gap=5)
    c.text((-3.0, 1.6), "10 to", pos="left", gap=0)
    c.text((-3.0, 1.1), "100 atm", pos="left", gap=0)
