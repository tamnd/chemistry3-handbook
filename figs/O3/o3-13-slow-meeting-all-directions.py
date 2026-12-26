"""O3, Chapter 13: slow meeting all directions."""

from _o3_13 import page, three_maps
from chb.figlib import FULL, figure


@figure("o3-13-slow-meeting-all-directions", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three maps of speeds for 0.39 eV. Model A foretells one spot at the right edge. Model B foretells a disc in the "
            "middle, the same on all sides. The measured picture is such a disc. Its bright part ends at 450 m/s, and the dashed "
            "circle is at 640 m/s. Model A has a cross and model B a hook.")
def slow_meeting_all_directions(c):
    page(c, FULL, 2.5)
    three_maps(c, "disc", (), 450, "640")
