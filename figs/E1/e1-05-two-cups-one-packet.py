"""E1, Chapter 5, fig:tea-opening. The same black tea in soft and in hard water: two photographs of Giacomin and co-authors 2023."""

from _e1_05 import lines, page, say

from chb.figlib import FULL, figure, photo


@figure("e1-05-two-cups-one-packet", size=(FULL, 1.85), kind="photograph",
        alt="Two photographs of black tea from above. In soft water the surface is dark and smooth. In hard water a shiny skin with straight cracks lies on the tea.")
def cups(c):
    page(c, FULL, 1.85)
    photo.show(c, photo.read("photos/tea-in-soft-water"), 4.2, (0, 3.95), credit=False)
    photo.show(c, photo.read("photos/tea-in-hard-water"), 4.2, (4.6, 3.95), credit=False)
    say(c, 2.1, 4.35, "soft water")
    say(c, 6.7, 4.35, "hard water")
    lines(c, 9.1, 3.6, ("Same tea,", "same mass, same time.", "The two waters differ", "in what the ground", "gave to them."), pos="right")
    say(c, 0, 0.35, "Photographs: C. E. Giacomin and co-authors 2023, CC BY 3.0", "mutedtext", "right")
