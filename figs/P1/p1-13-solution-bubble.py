"""P1, Chapter 13, fig:gas-solution-bubble. The same air at 20 m, at 10 m and at the surface, with its pressure and its volume."""

from _p1_13 import AIR, MARK, tint

from chb.figlib import FULL, figure

P0, G = 101.325, 9.81                                  # kPa, m/s2
DEEP = (20, 10, 0)
PRESS = [P0 + G * d for d in DEEP]
VOLUME = [PRESS[0] / p for p in PRESS]
assert [round(p, 1) for p in PRESS] == [297.5, 199.4, 101.3]
assert [round(v, 2) for v in VOLUME] == [1, 1.49, 2.94]
assert round(VOLUME[1] / VOLUME[0], 2) == 1.49 and round(VOLUME[2] / VOLUME[1], 2) == 1.97


@figure("p1-13-solution-bubble", size=(FULL, 2.6), kind="drawing",
        alt="Water with three bubbles at the depths 20, 10 and 0 metres. The pressures are 297.5, 199.4 and 101.3 kilopascals. "
            "The volumes are 1, 1.49 and 2.94 times the first one: the last ten metres add far more than the first ten.")
def solution_bubble(c):
    c.polygon([(0, -0.6), (3.4, -0.6), (3.4, 5.0), (0, 5.0)], fill=tint(AIR, 0.88), color="none", width=0)
    c.segment((0, 5.0), (3.4, 5.0), color=AIR, width=1.2)
    for d, p, v in zip(DEEP, PRESS, VOLUME, strict=True):
        y = 4.4 - 0.215 * d
        c.circle((1.7, y), 0.38 * v ** (1 / 3), fill="white", color=MARK, width=1.2)
        c.text((-0.15, y), f"{d} m deep" if d else "surface", pos="left", gap=3)
        c.text((3.7, y), f"{p:.1f} kPa", pos="right", gap=3)
        k = 1.05
        c.polygon([(6.0, y - 0.3), (6.0 + k * v, y - 0.3), (6.0 + k * v, y + 0.3), (6.0, y + 0.3)], fill=tint(MARK, 0.5), color=MARK, width=0.8)
        c.text((6.0 + k * v, y), f"{v:.2f}" if d < 20 else "1", pos="right", gap=4)
    for d, words in ((15, "1.49 times"), (5, "1.97 times")):
        c.text((6.1, 4.4 - 0.215 * d), words, pos="right", color="muted", gap=0)
    c.text((3.7, 5.25), "pressure", pos="right", gap=3)
    c.text((6.0, 5.25), "volume of the same air", pos="right", gap=0)
