"""F6, Chapter 6, fig:atw-mural. Dalton collects marsh gas, a painting by Ford Madox Brown."""

from _f6_06 import figure, page, photo


COLOURS = "real"


@figure("f6-06-photo-mural", size=(4.77, 2.55), aspect="auto", kind="photograph",
        alt="A painted scene at a pond. A man with glasses sits on the bank and stirs the bottom with a long stick. A boy lies on a "
            "plank over the water and holds a jar where the bubbles come up. On the left a woman and three children sit in the "
            "grass and look on, and one of the children has a fishing rod. Over the picture stands: Dalton collecting marsh fire gas.")
def photo_mural(c):
    page(c, 4.77, 2.55)
    photo.show(c, photo.read("photos/dalton-mural-brown"), 2.54 * 4.77 - 0.02, (0.01, 6.47), credit=False)
