"""I2, Chapter 8, fig:mlo-eg-pushed. The lower and the upper partner of one pair: added at the bottom, with nodes at the top."""

import math

from _i2_08 import AIMS, FLAT, FLOOR, WRONG, page, scene, sums
from chb.figlib import FULL, figure


@figure("i2-08-e-g-is-pushed-up", size=(FULL, 2.6), aspect="auto", kind="orbital",
        alt="Two drawings of the clover leaf on the axes with four ligand clouds, from above. Left, the lower one: each ligand cloud has the sign of the lobe that it meets, the ligand "
            "clouds are large and the lobes of the metal small, two electrons of a ligand pair. Right, the upper one: each ligand cloud has the opposite sign, there is a node in front of each ligand, "
            "the lobes of the metal are large. This is the upper shelf.")
def e_g_is_pushed_up(c):
    page(c, FULL, 2.6)
    good = sums()["x2-y2"]
    scene(c, (3.4, 3.7), 1.05, "x2-y2", good, reach=1.42, r=0.52, **FLAT)
    scene(c, (10.0, 3.7), 1.4, "x2-y2", [-u for u in good], reach=1.35, r=0.33, **FLAT)
    for k in range(4):
        a = math.pi / 2 * k
        u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        m = (10.0 + 1.5 * u[0], 3.7 + 1.5 * u[1])
        c.segment((m[0] - 0.42 * v[0], m[1] - 0.42 * v[1]), (m[0] + 0.42 * v[0], m[1] + 0.42 * v[1]), color=WRONG, width=1.3, dash="dashed")
    for x, hue, one, two in ((3.4, FLOOR, r"below: $\mathrm{e_g}$", "mostly ligand, no node"), (10.0, AIMS, r"above: $\mathrm{e_g^*}$, the upper shelf", "mostly metal, a node at each ligand")):
        c.text((x, 0.95), r"\strut " + one, gap=0, color=hue)
        c.text((x, 0.42), r"\strut " + two, gap=0, color="muted")
