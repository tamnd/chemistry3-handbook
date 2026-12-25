"""O3, Chapter 8, fig:kie-one. A ring takes a partner slowly and loses its hydrogen atom fast."""

import math

from _o3_08 import FULL, IN, LIGHT, figure, general, page, road, say
S3 = math.sqrt(3) / 2
HEXAGON = {1: (0, 1), 2: (S3, 0.5), 3: (S3, -0.5), 4: (0, -1), 5: (-S3, -0.5), 6: (-S3, 0.5)}


@figure("o3-08-one-does-not-mean-no", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="A benzene ring with its hydrogen atom takes a partner E in a slow step. A ring with a plus holds both H and E on one carbon atom. In a "
            "fast step it loses the hydrogen atom, and E stays on the ring. A line of energy under it has its high pass in the first step.")
def one_is_not_no(c):
    page(c, FULL, 2.6)
    y = 4.35
    up = {7: (0, 2)}
    general(c, "[c:1]1([CH3:7])[cH:2][cH:3][cH:4][cH:5][cH:6]1", 1.6, y, HEXAGON | up, names={7: "H"}, colours={7: LIGHT}, middle=True)
    d, at = general(c, "[C:1]1([CH3:7])([CH3:8])[CH:2]=[CH:3][CH2:4][CH:5]=[CH:6]1", 6.6, y, HEXAGON | {7: (-0.75, 1.8), 8: (0.75, 1.8)},
                    names={7: "H", 8: "E"}, colours={7: LIGHT, 8: IN}, middle=True)
    c.text((at(4)[0], at(4)[1] + 0.34), "$+$")
    general(c, "[c:1]1([CH3:8])[cH:2][cH:3][cH:4][cH:5][cH:6]1", 11.4, y, HEXAGON | {8: (0, 2)}, names={8: "E"}, colours={8: IN}, middle=True)
    c.arrow((2.75, y), (5.3, y), width=1.0)
    c.text((4.0, y), "$+\\,\\mathrm{E}^{+}$", pos="above", color=IN, gap=4)
    say(c, 4.0, y - 0.35, "slow")
    c.arrow((7.9, y), (10.2, y), width=1.0)
    c.text((9.05, y), "$-\\,\\mathrm{H}^{+}$", pos="above", color=LIGHT, gap=4)
    say(c, 9.05, y - 0.35, "fast")
    road(c, [(1.6, 0.5), (4.0, 2.7), (6.6, 1.5), (9.05, 2.0), (11.4, 0.3)], width=1.4)
    say(c, 4.8, 2.9, "the speed is set here", "mutedtext", "right")
    say(c, 10.0, 1.95, "H leaves here", "mutedtext", "right")
