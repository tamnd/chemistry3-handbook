"""E1, Chapter 6, fig:pan-opening. A steel pan with a crust of meat, and butter that slides in a pan with a coating."""

from _e1 import page

from chb.figlib import FULL, figure, photo


@figure("e1-06-crust-and-butter", size=(FULL, 2.3), kind="photograph",
        alt="Left a shiny steel pan from above. Dark brown and black crusts of meat stick to its floor, and between them the bare metal shows. "
            "Right a black pan with a coating. A piece of butter has slid over the floor and has left a white track of foam.")
def opening(c):
    page(c, FULL, 2.3)
    photo.show(c, photo.read("photos/steel-pan-crust"), 6.5, (0, 5.75), credit=False)
    photo.show(c, photo.read("photos/butter-in-coated-pan"), 6.6, (6.8, 5.6), credit=False)
    c.text((0, 0.62), "Photograph: austinevan, CC BY 2.0, made smaller", pos="right", gap=0)
    c.text((6.8, 0.75), "Photograph: DrCruse, CC BY-SA 3.0,", pos="right", gap=0)
    c.text((6.8, 0.32), "made smaller", pos="right", gap=0)
