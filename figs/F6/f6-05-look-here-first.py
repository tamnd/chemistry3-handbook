"""F6, Chapter 5, fig:tpo-look-first. The lower right corner of Plate IV of the Traite of 1789, from a scan of the Countway Library."""

from _f6_05 import FULL, W, figure, page, photo

COLOURS = "real"


@figure("f6-05-look-here-first", size=(FULL, 1.35), aspect="auto", kind="photograph",
        alt="The corner of an old engraved plate. Two thin double lines meet at the lower right. Inside them stand Fig. 14 and Fig. "
            "15 below the lower ends of two vessels. Outside the lines, in small slanted letters, stands: Paulze Lavoisier Sculp.")
def look_here_first(c):
    page(c, FULL, 1.35)
    photo.show(c, photo.read("photos/traite-1789-plate-iv-corner"), W - 0.02, (0.01, 3.41), credit=False)
