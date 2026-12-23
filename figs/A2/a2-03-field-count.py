"""A2, Chapter 3, fig:twp-field. The fourteen questions with the third one lit, and what it means: atoms from a bag, a group of peaks, a number of atoms."""

from _a2_03 import FULL, MASS, STRUT, WIDE, figure, halogen, halogens, page, small, strip, tint


@figure("a2-03-field-count", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="Fourteen fields with the questions of the chapters. The third one, count the chances, is lit. Below it three "
            "pictures: a bag with light and heavy atoms, a group of three peaks with a bracket, and a card with the question "
            "which atoms and how many.")
def field_count(c):
    page(c, FULL, 2.35)
    strip(c, 0, WIDE, 5.92, 3)
    c.polygon([(0.75, 0.75), (3.55, 0.75), (3.85, 1.5), (3.35, 2.75), (3.55, 3.2), (0.75, 3.2), (0.95, 2.75), (0.45, 1.5)], color="ink", width=1.0, fill="#F5E6C8")
    c.segment((0.95, 2.75), (3.35, 2.75), color="ink", width=1.0)
    for k, (x, y) in enumerate(((1.0, 1.25), (1.75, 1.15), (2.5, 1.2), (3.25, 1.3), (1.35, 1.95), (2.1, 1.9), (2.9, 2.0))):
        halogen(c, x, y, 0.3, "Br", heavy=k % 2 == 1)
    c.text((2.15, 0.33), STRUT + "a bag of atoms")
    c.arrow((4.15, 1.9), (5.0, 1.9), color="ink", width=1.4)
    small(c, (5.2, 8.3, 0.8, 2.75), halogens(0, 2), room=1.0, width=5)
    c.path([(5.85, 2.95), (5.85, 3.15), (7.65, 3.15), (7.65, 2.95)], color="ink", width=1.0)
    c.text((6.75, 0.33), STRUT + "one group of peaks")
    c.arrow((8.5, 1.9), (9.35, 1.9), color="ink", width=1.4)
    c.rounded_rect(9.55, 0.85, 13.3, 3.1, 0.12, color=MASS, width=1.2, fill=tint(MASS, 0.9))
    c.text((11.42, 2.35), STRUT + "Which atoms?")
    c.text((11.42, 1.6), STRUT + "How many?")
    c.text((11.42, 0.33), STRUT + "what you read")
