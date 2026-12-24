"""F7, Chapter 2, fig:knd-ethane-turned. Ethane in three positions, at a slant and along the bond."""

import math

from _f7 import MIRROR, page
from _f7_02 import along, box_name, ethane, fits, half_turn, mirror, show

from chb.figlib import FULL, figure


@figure("f7-02-ethane-turned-by-degrees", size=(FULL, 3.5), kind="molecule-3d",
        alt="Three positions of ethane, from the side and along the bond. At 0 degrees each back hydrogen atom hides behind a front one, and there are three axes across and three mirrors along, on the same lines. At 30 degrees there are three axes across and no mirror. At 60 degrees there are three axes across, and three mirrors between them.")
def three(c):
    page(c, FULL, 3.5)
    for k, (twist, name, count) in enumerate(((0, "D3h", 12), (30, "D3", 6), (60, "D3d", 12))):
        x = 2.2 + 4.52 * k
        model = ethane(twist)
        # front dots at 90, 210, 330 on the page; the back ones are twist degrees further, clockwise or not does not matter for the lists
        front = [90 + 120 * j for j in range(3)]
        back = [a + twist for a in front]
        lines = [(90 + twist / 2 + 60 * j) % 180 for j in range(3)]
        planes = [] if twist == 30 else [(90 + 60 * j) % 180 for j in range(3)]
        for a in range(3):                                                        # the same lines in space, checked on the places
            t = math.radians(twist / 2 + 60 * a)
            assert fits(model[1], half_turn((math.cos(t), 0, math.sin(t))))
            t = math.radians(60 * a)
            assert fits(model[1], mirror((-math.sin(t), 0, math.cos(t)))) == (twist != 30)
        assert fits(model[1], mirror((0, 1, 0))) == (twist == 0)
        show(c, model, (38, 18, 0.92, (x, 6.7)), [("a", (0, 1, 0), 3, 1.75)])
        along(c, (x, 2.75), 1.05, front, back, lines=lines, planes=planes, ends=1.4)
        c.label((x - 1.75, 8.4), rf"{twist}^\circ", pos="center", size="large")
        c.label((x - 0.75, 0.4), box_name(name), pos="center")
        c.text((x + 0.45, 0.4), f"{count} moves", size="footnotesize")
        if k:
            c.segment((x - 2.26, 0.2), (x - 2.26, 8.7), color="light", width=0.7)
    assert MIRROR
