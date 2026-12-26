"""O3, Chapter 13: opening two camera pictures."""

from _o3_13 import came, camera, page, words
from chb.figlib import FULL, figure


@figure("o3-13-opening-two-camera-pictures", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two round maps of the speed of iodide. Left, for a meeting with 0.39 eV: a shaded disc in the middle, the same on "
            "all sides, with a dashed circle at 640 m/s. Right, for 1.90 eV: a dark spot at the right edge of a dashed circle at "
            "1040 m/s, and a weak shade in the middle.")
def opening_two_camera_pictures(c):
    page(c, FULL, 2.75)
    for x, r, t, v, s in ((3.9, 2.0, "slow chloride, 0.39 eV", "640 m/s", 0), (10.6, 2.6, "fast chloride, 1.90 eV", "1,040 m/s", 1)):
        if s:
            camera(c, x, 3.35, r, "middle", [(0.93, 27, 0, 1.0)])
        else:
            camera(c, x, 3.35, r, "disc")
        came(c, x, 3.35, r, length=0.75)
        words(c, x, 6.6, t)
        words(c, x, 3.35 - r - 0.32, v, "mutedtext")
