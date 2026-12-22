"""P1, Chapter 3, fig:lim-lab-setup. The things of the home lab on one scale of length: what stands on the balance, and
the five cups that wait for the last question."""

from _p1_03 import ACID, ACIDS, SODA, WATER

from chb.figlib import BACK, FILL, FULL, figure, tint

CUP_R, CUP_H = 4.2, 10.5                               # cm, a cup of a bit more than half a litre
assert 550 < 3.1416 * CUP_R ** 2 * CUP_H < 600 and round(50 / (3.1416 * CUP_R ** 2), 1) == 0.9
ALT = ("Left: a pocket scale with a light plate on it. On the plate stand a wide open plastic cup with soda in 50 millilitres "
       "of water and a folded paper with the acid. Right: five open cups in a row with the numbers 1 to 5, and below each "
       "one its acid: 0.5, 1.0, 1.5, 2.0 and 3.0 grams.")


def cup(c, x, y, k=1.0, name=""):
    r, h, w = k * CUP_R, k * CUP_H, k * 0.9
    c.path([(x - r, y + w), (x - r, y), (x + r, y), (x + r, y + w)], closed=True, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.path([(x - r, y + h), (x - r, y), (x + r, y), (x + r, y + h)], width=1.1)
    if name:
        c.rounded_rect(x - 0.45 * r, y + 0.42 * h, x + 0.45 * r, y + 0.75 * h, 0.3, width=0.6, fill="white")
        c.text((x, y + 0.585 * h), name, pos="center")


@figure("p1-03-lab-setup", size=(FULL, 2.1), kind="apparatus", alt=ALT)
def lab_setup(c):
    c.segment((0, 0), (78, 0), color="muted", width=0.8, layer=BACK)
    c.path([(6.5, 0), (21.5, 0), (21.5, 2.6), (6.5, 2.6)], closed=True, width=0.9, fill=tint("ink", 0.86))
    c.rounded_rect(9.8, 0.35, 18.2, 2.25, 0.3, width=0.5, fill="white")
    c.text((14, 1.3), "74.76 g", pos="center", size="footnotesize")
    c.path([(2.2, 3.6), (3.4, 2.7), (25.6, 2.7), (26.8, 3.6)], width=1.4, color="muted")
    cup(c, 9, 3.1, name="2")
    c.path([(16.5, 4.7), (19.6, 3.2), (22.7, 4.7)], width=1.0)
    c.path([(17.9, 4.15), (19.1, 4.7), (20.3, 4.65), (21.3, 4.15), (19.6, 3.3)], closed=True, width=0.6, color=ACID, fill=tint(ACID, 0.7))
    c.text((14.6, 11.2), "2.0 g of soda", pos="right", gap=0, color=SODA)
    c.text((14.6, 9.2), "in 50 mL of water", pos="right", gap=0)
    c.text((19.6, 6.4), "1.0 g of acid", pos="center", color=ACID)
    c.text((14, -1.6), "one cup on the scale, before", pos="center")
    for i, a in enumerate(ACIDS):
        x = 36 + 9.6 * i
        cup(c, x, 0, 0.9, str(i + 1))
        c.text((x, -1.6), f"{a:.1f} g", pos="center", color=ACID)
