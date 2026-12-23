"""E1, Chapter 9, fig:scl-solution-tree. Solution: the way of five stains through the three questions."""

from _e1 import page
from _e1_09 import BAD, GOOD, STONE
from _e1_ideas import box, link

from chb.figlib import FULL, figure

ROWS = (("kettle", "stone", "steel", "a descaler, by its label"), ("pan", "fat", "steel", "dish soap, warm water"), ("tub", "rust", "old enamel", "ask the maker first"),
        ("shirt", "colour", "white cotton?", "a bleach, by its label"), ("handle", "germs", "metal", "clean, rinse, and stop"))


@figure("e1-09-solution-the-tree", size=(FULL, 2.6), kind="graph",
        alt="Five rows with three steps each. Kettle: stone, on steel, a descaler by its label. Pan: fat, on steel, dish soap and warm water. Tub: rust, on "
            "old enamel, ask the maker first. Shirt: colour, perhaps white cotton, a bleach by its label. Handle: germs, on metal, clean, rinse and "
            "stop.")
def ways(c):
    page(c, FULL, 2.6)
    for x, words in ((2.9, "what is it?"), (6.3, "what is under it?"), (11.0, "what comes next?")):
        c.text((x, 6.25), words, color="mutedtext")
    for k, (place, kind, ground, act) in enumerate(ROWS):
        y = 5.4 - 1.17 * k
        c.text((0.05, y), f"{k + 1}. {place}", pos="right", gap=0)
        a = box(c, 2.9, y, 1.7, 0.8, kind, STONE, strong=True)
        b = box(c, 6.3, y, 2.8, 0.8, ground)
        d = box(c, 11.0, y, 4.6, 0.8, act, BAD if k == 2 else GOOD)
        link(c, a, b)
        link(c, b, d)
