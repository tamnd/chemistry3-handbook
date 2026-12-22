"""P1, Chapter 12, fig:mag-opening. Liquid oxygen beside a magnet: photos/liquid-oxygen-magnet."""

from chb.figlib import FULL, figure, photo


@figure("p1-12-opening", size=(FULL, 2.2), kind="photograph",
        alt="A dark photograph. Under a cold round vessel two steel poles with screw threads face each other. A thin "
            "bright thread of liquid leaves the vessel, bends to the right and ends at the tip of the right pole.")
def opening(c):
    p = photo.show(c, photo.read("photos/liquid-oxygen-magnet"), width=6.4)
    p.label((60, 40), "cold vessel", to=(-1.0, 0.1))
    p.label((60, 210), "pole of a magnet", to=(-1.0, 0))
    p.label((256, 195), "liquid oxygen", to=(3.75, -0.2))
    p.label((430, 170), "other pole", to=(1.0, 0.5))
