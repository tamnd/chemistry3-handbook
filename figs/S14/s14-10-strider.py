"""S14, Chapter 10, fig:ice-strider. A water strider on the water."""

from _s14 import page

from chb.figlib import FULL, figure, photo


@figure("s14-10-strider", size=(FULL, 3.2), kind="photograph",
        alt="A brown insect with a thin body stands on calm water on four long, thin legs. Under each leg the water is pressed down to a hollow that shines white and blue. The "
            "body does not touch the water, and its mirror image is below it.")
def strider(c):
    page(c, FULL, 3.2)
    photo.show(c, photo.read("photos/water-strider"), 7.6, (2.93, 8.0), bar=False, credit=False)
    c.text((6.73, 0.4), "Photograph: Charles J. Sharp, CC BY-SA 4.0", size="tiny", color="mutedtext")
