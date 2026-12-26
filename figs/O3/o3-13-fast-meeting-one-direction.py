"""O3, Chapter 13: fast meeting one direction."""

from _o3_13 import page, three_maps
from chb.figlib import FULL, figure


@figure("o3-13-fast-meeting-one-direction", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three maps of speeds for 1.90 eV. Model A foretells one spot at the right edge. Model B foretells a disc. The "
            "measured picture has a strong spot at the right edge, near 1000 m/s, and weak shade in the middle. Model A has a "
            "hook, and model B has a cross.")
def fast_meeting_one_direction(c):
    page(c, FULL, 2.5)
    three_maps(c, "middle", [(0.93, 27, 0, 1.0)], 1000, "1,040")
