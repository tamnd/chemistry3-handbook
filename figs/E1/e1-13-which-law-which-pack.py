"""E1, Chapter 13, fig:cla-which-law. Four kinds of pack in the European Union, and what is special on each."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT, PLUM, note
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-13-which-law-which-pack", size=(FULL, 2.9), kind="map",
        alt="A map with the question what kind of product is it on top, and four boxes under it: food, cosmetic, cleaner, medicine. Food: a full "
            "list, free under 2 percent, allergens stand out. Cosmetic: a full list, free under 1 percent, one name for all countries. Cleaner: "
            "ranges for some groups, hazard signs when hazardous. Medicine: active substance with its amount, and a leaflet.")
def laws(c):
    page(c, FULL, 2.9)
    top = box(c, 6.73, 6.75, 5.6, 0.8, "What kind of product is it?", colour="#6B7280", strong=True)
    for x, name, lines, colour in ((1.75, "food", ("a full list", r"free under 2\,\%", "allergens", "stand out"), FRONT),
                                   (5.07, "cosmetic", ("a full list", r"free under 1\,\%", "one name for", "all countries"), BACK_SIDE),
                                   (8.39, "cleaner", ("no full list", "ranges for", "some groups", "hazard signs"), CAN),
                                   (11.71, "medicine", ("active substance", "with its amount", "a leaflet", "(Chapter 12)"), PLUM)):
        b = box(c, x, 4.6, 2.9, 0.8, name, colour=colour, strong=True)
        link(c, top, b)
        box(c, x, 2.3, 3.1, 2.7, "", colour=colour)
        note(c, x, 3.15, lines, "center", step=0.56)
        c.segment((x, 4.2), (x, 3.65), color=colour, width=0.9)
    note(c, 6.73, 0.4, "European Union; a spray can of any kind has its own warnings", "center", "mutedtext")
