"""E1, Chapter 6, fig:pan-two-drops. Two photographs of water on polycarbonate, before and after a treatment with a plasma."""

from _e1 import page

from chb.figlib import FULL, figure, photo


@figure("e1-06-two-drops-on-one-plastic", size=(FULL, 2.2), kind="photograph",
        alt="Two dark drops on a bright ground, seen from the side. Left, on the plastic as it was, the drop is half a ball, and the instrument has "
            "drawn green angles of 90 degrees at its two edges. Right, after the treatment, the drop is a flat cap with angles of 19 degrees.")
def two(c):
    page(c, FULL, 2.2)
    photo.show(c, photo.read("photos/drop-on-untreated-plastic"), 6.5, (0, 4.95), credit=False)
    photo.show(c, photo.read("photos/drop-on-treated-plastic"), 6.5, (6.9, 4.95), credit=False)
    c.text((3.25, 5.3), "the plastic as it was", pos="center")
    c.text((10.15, 5.3), "after the plasma", pos="center")
    c.text((0, 0.3), "Photographs: HaefnerP, CC BY-SA 4.0, cut and made smaller", pos="right", gap=0)
