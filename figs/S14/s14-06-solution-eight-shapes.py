"""S14, Chapter 6, fig:shp-solution-eight-shapes. The eight shapes with their names and their lone pairs."""

import re

from _s14 import page
from _s14_06 import EIGHT, shape

from chb.figlib import FULL, figure

NAMES = ["SiCl4", "CS2", "PH3", "SF6", "SO2", "BF3", "PF5", "OF2"]


@figure("s14-06-solution-eight-shapes", size=(FULL, 3.1), kind="molecule-3d",
        alt="The eight models in colour with their formulas. A silicon tetrachloride, B carbon disulfide, C phosphane with one orange drop, D "
            "sulfur hexafluoride, E sulfur dioxide with one drop, F boron trifluoride, G phosphorus pentafluoride, H oxygen difluoride with two drops.")
def eight(c):
    page(c, FULL, 3.1)
    for k, (n, lone, a, b, way, turn, tilt, up) in enumerate(EIGHT):
        x, y = 1.75 + 3.35 * (k % 4), 6.0 - 3.9 * (k // 4)
        shape(c, n, lone, places=way, turn=30 if NAMES[k] == "OF2" else turn, tilt=tilt, scale=0.88, at=(x, y + up), centre=a, ends=b, bond=1.35)
        c.text((x - 1.45, y + 1.4), rf"\textbf{{{'ABCDEFGH'[k]}}}")
        c.label((x, y - 1.75), r"\mathrm{" + re.sub(r"(\d)", r"_\1", NAMES[k]) + "}", pos="center", size="small")
