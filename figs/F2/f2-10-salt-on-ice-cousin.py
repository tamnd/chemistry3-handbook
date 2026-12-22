"""F2, Chapter 10, fig:mel-road. A road at −3 °C, before and after the salt truck."""

import random

from _f2_10 import MELT, STRANGER, thermometer, tint

from chb.figlib import FULL, figure

ROAD, RUBBER = "#5B5F66", "#2B2D31"


@figure("f2-10-salt-on-ice-cousin", size=(FULL, 2.0), panels=2, kind="drawing",
        alt="Two pictures of a wheel on a road, cut open, beside a thermometer at minus 3 degrees Celsius. In the first a layer of ice lies between the wheel and the road. In the "
            "second there are grains of salt, the ice is gone, and a thin layer of salt water lies on the road.")
def road(a, b):
    rnd = random.Random(4)
    for c, salted in ((a, False), (b, True)):
        c.view(0, 12, -0.4, 5.6)
        c.polygon([(0, 0), (12, 0), (12, 1.1), (0, 1.1)], fill=tint(ROAD, 0.45), color=None)
        for _ in range(60):
            c.circle((rnd.uniform(0.1, 11.9), rnd.uniform(0.1, 1.0)), rnd.uniform(0.04, 0.11), fill=tint(ROAD, 0.1 if rnd.random() < 0.5 else 0.7), color=None, n=10)
        top = 1.3 if salted else 1.75
        if salted:
            c.polygon([(0, 1.1), (12, 1.1), (12, top), (0, top)], fill=tint(MELT, 0.45), color=None)
        else:
            up = [(12 - 0.5 * i, 1.75 + rnd.uniform(-0.06, 0.06)) for i in range(25)]
            c.path([(0, 1.1), (12, 1.1), *up], closed=True, fill="#EEF5FA", color="#9DB9CC", width=0.7)
            for i in range(9):
                x = 0.6 + 1.3 * i
                c.path([(x, 1.65), (x + 0.2, 1.45), (x + 0.1, 1.25)], color="#9DB9CC", width=0.5)
        c.circle((5.2, top + 1.7), 1.7, fill=RUBBER, color="ink", width=0.8)
        c.circle((5.2, top + 1.7), 1.0, fill=tint(ROAD, 0.7), width=0.8)
        c.circle((5.2, top + 1.7), 0.2, fill="white", width=0.7)
        if salted:
            for i in range(13):
                x = 0.5 + 0.9 * i + rnd.uniform(-0.2, 0.2)
                c.rounded_rect(x, 1.12, x + 0.15, 1.27, 0.02, fill=tint(STRANGER, 0.55), color=STRANGER, width=0.4)
        thermometer(c, 10.1, 2.3, 2.9, 1.0, r=0.16, bulb=0.28)
        c.text((9.7, 3.9), "−3 °C", pos="left", gap=0, size="small")
        c.caption = "salt: a wet road" if salted else "no salt: ice"
