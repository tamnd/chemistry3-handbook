"""P2, Chapter 1, fig:eqp-lab-setup. All things of the home lab of the lost mass, on one scale, with their amounts."""

from _p2_01 import ACID, SODA, WATER

from chb.figlib import BACK, FILL, FULL, figure, tint

UP, LOW = 22.0, 3.6                                    # the floors of the two rows, in cm: the drawing has one scale
CUP_R, CUP_H = 4.2, 10.5                               # cm, a cup of a bit more than half a litre
assert 550 < 3.1416 * CUP_R ** 2 * CUP_H < 600 and round(100 / (3.1416 * CUP_R ** 2), 1) == 1.8
ALT = ("A drawing of the things for the lab. Upper row: a bag of baking soda with 36 g, a bag of citric acid with 30 g, a teaspoon, "
       "a measuring cup with 100 millilitres of water and safety glasses. Lower row: a pocket scale with a light plate on it. "
       "On the plate stand a wide open cup with the acid in water and a folded paper with the soda. "
       "Beside it a phone films the number of the scale.")


def bag(c, x, y, w, h, colour, words):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + 0.46 * w, y + h), (x - 0.46 * w, y + h)], closed=True, width=0.9,
           fill=tint(colour, 0.8), color=colour)
    c.segment((x - 0.46 * w, y + 0.85 * h), (x + 0.46 * w, y + 0.85 * h), width=0.6, color=colour)
    c.text((x, y + 0.42 * h), words, pos="center", color=colour)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.3 - 1.75 * i), line, pos="center")


@figure("p2-01-lab-setup", size=(FULL, 3.2), kind="apparatus", alt=ALT)
def lab_setup(c):
    for y in (UP, LOW):
        c.segment((0, y), (62, y), color="muted", width=0.8, layer=BACK)
    bag(c, 6, UP, 8.5, 11, SODA, "soda")
    names(c, 6, UP, "baking soda", "36 g")
    bag(c, 19, UP, 8, 9.5, ACID, "acid")
    names(c, 19, UP, "citric acid", "30 g")
    c.path([(27, UP + 1.0), (28, UP + 0.2), (30.2, UP + 0.2), (31.2, UP + 1.0), (39, UP + 1.7)], width=1.3, smooth=True)
    c.path([(27, UP + 1.0), (31.2, UP + 1.0)], width=0.8)
    names(c, 33, UP, "a dry spoon")
    c.path([(43, UP + 1.0 * 100 / 28.3), (43, UP), (49, UP), (49, UP + 100 / 28.3)], closed=True, color=None, fill=tint(WATER, 0.75),
           layer=FILL)
    c.path([(43, UP + 7.5), (43, UP), (49, UP), (49, UP + 7.5)], width=1.0)
    for k in (1, 2):
        c.segment((49, UP + k * 100 / 28.3), (47.6, UP + k * 100 / 28.3), width=0.7)
    names(c, 46, UP, "water", "100 mL for each cup")
    for x in (56.4, 61.6):
        c.rounded_rect(x - 2.3, UP + 1.2, x + 2.3, UP + 4.6, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((58.7, UP + 3.4), (59.3, UP + 3.4), width=1.2)
    names(c, 59.3, UP, "safety glasses")
    # what stands on the scale
    c.path([(12.5, LOW), (27.5, LOW), (27.5, LOW + 2.6), (12.5, LOW + 2.6)], closed=True, width=0.9, fill=tint("ink", 0.86))
    c.rounded_rect(16.0, LOW + 0.4, 24.0, LOW + 2.2, 0.3, width=0.5, fill="white")
    c.text((20, LOW + 1.3), "126.74 g", pos="center")
    pan = LOW + 2.6
    c.path([(8.2, pan + 1.0), (9.4, pan + 0.1), (31.6, pan + 0.1), (32.8, pan + 1.0)], width=1.4, color="muted")
    x, y = 15.0, pan + 0.5
    c.path([(x - CUP_R, y + 1.8), (x - CUP_R, y), (x + CUP_R, y), (x + CUP_R, y + 1.8)], closed=True, color=None,
           fill=tint(ACID, 0.75), layer=FILL)
    c.path([(x - CUP_R, y + CUP_H), (x - CUP_R, y), (x + CUP_R, y), (x + CUP_R, y + CUP_H)], width=1.1)
    c.path([(22.5, y + 1.6), (25.6, y + 0.1), (28.7, y + 1.6)], width=1.0)
    c.path([(23.6, y + 1.15), (25.0, y + 2.0), (26.4, y + 1.9), (27.6, y + 1.15), (25.6, y + 0.15)], closed=True, width=0.6, color=SODA,
           fill=tint(SODA, 0.8))
    c.text((10.2, y + 6.5), "5 g of acid in water", pos="left", gap=0)
    c.text((10.2, y + 4.75), "wide and open", pos="left", gap=0)
    c.text((26.2, y + 4.2), "2 to 10 g of soda", pos="right", gap=0, color=SODA)
    names(c, 20, LOW, "scale to 0.01 g, with a light plate")
    # the phone, on edge, films the number
    c.rounded_rect(46, LOW, 58, LOW + 6.6, 0.8, width=1.1, fill="muted")
    c.path([(47.2, LOW + 0.7), (56.8, LOW + 0.7), (56.8, LOW + 5.9), (47.2, LOW + 5.9)], closed=True, width=0.5, fill="white")
    c.text((52, LOW + 3.3), "126.74 g", pos="center")
    names(c, 52, LOW, "a phone films the number")
