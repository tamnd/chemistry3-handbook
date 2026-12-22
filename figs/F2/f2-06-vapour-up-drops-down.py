"""F2, Chapter 6, fig:bat-vapour-up-drops-down. The wall of the inner tube of a condenser, much enlarged: vapour, a film of liquid, glass, cooling water."""

import random

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-06-vapour-up-drops-down", size=(FULL, 3.0), kind="particles",
        alt="A strip of the wall of a condenser, enlarged. On the left are molecules of water far apart, in the vapour that goes up. At the wall they are close together in a film that runs down. "
            "Behind the glass flows the cooling water, also with its molecules close together. An arrow for the heat goes through the glass, and no molecule does.")
def wall(c):
    c.view(-17, 17, -1.4, 13.6)
    rnd = random.Random(6)
    c.path([(-15, 0), (-0.9, 0), (-0.9, 12), (-15, 12)], closed=True, color=None, fill=tint(HOT, 0.93))
    c.path([(-3.6, 0), (-0.9, 0), (-0.9, 12), (-3.6, 12)], closed=True, color=None, fill=tint(COLD, 0.80))
    c.path([(-0.9, 0), (0.9, 0), (0.9, 12), (-0.9, 12)], closed=True, fill="#E6E9EC", width=0.9)
    c.path([(0.9, 0), (9.5, 0), (9.5, 12), (0.9, 12)], closed=True, color=None, fill=tint(COLD, 0.72))
    for i in range(8):
        for k in range(12):
            x, y = 1.75 + 1.02 * i + (0.45 if k % 2 else 0), 0.6 + 0.98 * k
            if x < 9.2 and not (4.6 < y < 7.4 and x < 5.6):
                ch.molecule(c, (x + rnd.uniform(-0.06, 0.06), y + rnd.uniform(-0.06, 0.06)), "H2O", r=0.36, turn=rnd.uniform(0, 360), show="none")
    for i in range(2):
        for k in range(12):
            ch.molecule(c, (-3.0 + 1.1 * i + rnd.uniform(-0.06, 0.06), 0.6 + 0.98 * k + (0.3 if i else 0)), "H2O", r=0.36, turn=rnd.uniform(0, 360), show="none")
    gas = []
    while len(gas) < 11:
        p = (rnd.uniform(-14.2, -4.9), rnd.uniform(0.8, 11.2))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 5.5 for q in gas) and not (-10.4 < p[0] < -8.4 and 3.0 < p[1] < 9.4):
            gas.append(p)
            ch.molecule(c, p, "H2O", r=0.36, turn=rnd.uniform(0, 360), show="none")
    c.path([(-9.4, 3.6), (-9.4, 8.8)], arrow="->", width=2.2, color=HOT)
    c.path([(-4.1, 8.8), (-4.1, 3.6)], arrow="->", width=2.2, color=COLD)
    c.path([(-1.6, 5.6), (5.0, 5.6)], arrow="->", width=3.0, color=HOT)
    c.text((3.4, 6.6), "heat", gap=0, size="small", color=HOT)
    for x, words in ((-9.4, "vapour, going up"), (-2.6, "liquid"), (0.2, "glass"), (5.4, "cooling water")):
        c.text((x, 12.7), words, gap=0, size="small")
    ch.not_to_scale(c, (9.4, -0.8), pos="left")
