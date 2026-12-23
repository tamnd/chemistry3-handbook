"""E1, Chapter 9, fig:scl-opening. A crust in a kettle, and one roll of wire twice: descaled, and weeks later."""

from _e1 import page
from _e1_09 import name_in_photo

from chb.figlib import FULL, figure, photo


@figure("e1-09-kettle-before-and-after", size=(FULL, 2.3), kind="photograph",
        alt="Left the floor of a blue kettle from above. Pale grey layers with steps lie on it, and yellow-white flakes on them. In a few "
            "places the dark blue of the kettle shows. Right one roll of steel wire twice: dark and shiny after descaling, and with a pale "
            "rough coat after several weeks in a kettle.")
def twice(c):
    page(c, FULL, 2.3)
    a = photo.show(c, photo.read("photos/kettle-crust"), 6.5, (0, 5.75))
    name_in_photo(c, a, (370, 610), "bare kettle", to=(1.3, 0.35))
    name_in_photo(c, a, (420, 330), "flakes", to=(-1.6, 1.2))
    b = photo.show(c, photo.read("photos/kettle-mesh-twice"), 6.6, (6.8, 4.75), credit=False)
    c.text((6.8, 1.2), "Photograph at the right: Zinnmann,", pos="right", gap=0)
    c.text((6.8, 0.75), "CC BY-SA 3.0, cut, with labels CC BY-SA 3.0", pos="right", gap=0)
    c.text((b.p((225, 0))[0], 5.1), "just descaled")
    c.text((b.p((735, 0))[0], 5.1), "some weeks later")
