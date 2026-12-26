"""I2, Chapter 8, fig:mlo-one-sigma. One cloud of the metal and one cloud of a ligand: apart, added, and with a node between them."""

import math

from _i2_08 import AIMS, GREY, INSIDE, WRONG, page, scene, tint
from chb.figlib import FULL, figure


@figure("i2-08-one-sigma-cloud", size=(FULL, 2.45), aspect="auto", kind="orbital",
        alt="Three drawings of the same two clouds. Apart: the cloud z squared of a metal with a plus lobe up, and above it a round plus cloud of a "
            "ligand. Added: the two plus parts flow together between the atoms, words: low, the electrons are between the two. Cancelled: the ligand "
            "cloud is minus, a broken line of the node lies between, words: high.")
def one_sigma_cloud(c):
    page(c, FULL, 2.45)
    up = [0, 0, 0, 0, 0.41, 0]
    c.segment((4.5, 0.4), (4.5, 5.9), color="light", width=0.8)
    scene(c, (2.1, 2.7), 1.15, "z2", up, turn=0, tilt=12, reach=2.05, r=0.42)
    c.text((3.0, 5.0), "ligand", pos="right", gap=0, color=INSIDE)
    c.text((3.0, 2.7), "metal", pos="right", gap=0, color=AIMS)
    c.polygon([(6.7 + 0.75 * math.cos(k * math.pi / 30), 4.0 + 1.3 * math.sin(k * math.pi / 30)) for k in range(60)], fill=tint(GREY, 0.85), color="muted", width=0.8)
    scene(c, (6.7, 2.7), 1.15, "z2", up, turn=0, tilt=12, reach=1.5, r=0.42)
    scene(c, (11.1, 2.7), 1.15, "z2", [-u for u in up], turn=0, tilt=12, reach=1.75, r=0.42)
    c.segment((10.1, 4.02), (12.1, 4.02), color=WRONG, width=1.3, dash="dashed")
    c.text((12.2, 4.02), "node", pos="right", gap=0, color=WRONG)
    for x, one, two in ((2.1, "apart", "two waves"), (6.7, "added", "low: a bond"), (11.1, "cancelled between", "high: against a bond")):
        c.text((x, 0.9), r"\strut " + one, gap=0)
        c.text((x, 0.4), r"\strut " + two, gap=0, color="muted")
