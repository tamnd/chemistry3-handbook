"""S13, Chapter 5, fig:fla-one-metal-two-colours. Copper with two partners: the case that the rule does not cover."""

from _s13 import page

from chb.figlib import HALF, figure, photo


@figure("s13-05-one-metal-two-colours", size=(HALF, 2.65), kind="photograph",
        alt="Two photographs of the same burner. With copper sulfate the flame is green. With copper chloride it has a blue edge at the top, a green one at the bottom and a white middle.")
def copper(c):
    page(c, HALF, 2.65)
    w = 2.45
    left = (2.54 * HALF - 2 * w - 0.3) / 2
    for i, (img, partner) in enumerate(((photo.read("photos/flame-copper-sulfate"), "sulfate"), (photo.read("photos/flame-copper-chloride"), "chloride"))):
        x = left + i * (w + 0.3)
        photo.show(c, img, w, at=(x, 6.7), credit=False)
        c.text((x + w / 2, 0.75), rf"\strut copper {partner}", gap=0)
    c.text((1.27 * HALF, 0.3), "Photographs: S k y r, CC BY 4.0, cut", gap=0, size="small", color="mutedtext")
