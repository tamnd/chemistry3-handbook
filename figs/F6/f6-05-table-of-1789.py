"""F6, Chapter 5, fig:tpo-table. The 33 simple substances of 1789 in their four groups, with a mark for what each of them is today."""

from _f6_05 import FULL, GREY, RED, SOURCE, W, box, figure, page, say

NONE = ("Light", "Caloric")
HIDES = ("Muriatic radical", "Fluoric radical", "Boracic radical", "Lime", "Magnesia", "Barytes", "Argill", "Silex")
METALS = ("Antimony", "Arsenic", "Bismuth", "Cobalt", "Copper", "Gold", "Iron", "Lead", "Manganese", "Mercury", "Molybdena", "Nickel", "Platina", "Silver", "Tin", "Tungstein", "Zinc")
COLUMNS = ((0.2, "in all of nature", (*NONE, "Oxygen", "Azote", "Hydrogen")),
           (3.45, "no metals", ("Sulphur", "Phosphorus", "Charcoal", *HIDES[:3])),
           (6.75, "metals", METALS[:9]), (8.95, "", METALS[9:]),
           (11.2, "earths", HIDES[3:]))
ALL = [name for column in COLUMNS for name in column[2]]
assert len(ALL) == len(set(ALL)) == 33 and len(HIDES) == 8 and len(ALL) - len(HIDES) - len(NONE) == 23


def mark(c, x, y, name):
    """A cross for no substance, an open square for a hidden element, a filled square for an element."""
    r = 0.11
    if name in NONE:
        c.segment((x - r, y - r), (x + r, y + r), color=RED, width=1.6)
        c.segment((x - r, y + r), (x + r, y - r), color=RED, width=1.6)
    else:
        box(c, x - r, y - r, x + r, y + r, "white" if name in HIDES else SOURCE, SOURCE, 1.2)


@figure("f6-05-table-of-1789", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Four groups of names with a mark before each. Light and caloric have a cross. Oxygen, azote, hydrogen, sulphur, "
            "phosphorus, charcoal and the seventeen metals from antimony to zinc have a filled square: 23. The muriatic, fluoric "
            "and boracic radicals and the earths lime, magnesia, barytes, argill and silex have an open square: 8.")
def table_of_1789(c):
    page(c, FULL, 2.85)
    for x, head, names in COLUMNS:
        if head:
            say(c, x, 6.75, rf"\textbf{{{head}}}", pos="right")
        for k, name in enumerate(names):
            y = 6.15 - 0.5 * k
            mark(c, x + 0.12, y, name)
            say(c, x + 0.38, y, name, pos="right")
    for x in (3.25, 6.55, 11.0):
        c.segment((x, 1.75), (x, 6.95), color=GREY, width=0.6)
    c.segment((0.1, 1.2), (W - 0.1, 1.2), color=GREY, width=0.6)
    for x, name, words in ((0.3, "Zinc", "an element today: 23"), (5.0, "Lime", "hides an element: 8"), (9.45, "Light", "no substance: 2")):
        mark(c, x, 0.65, name)
        say(c, x + 0.28, 0.65, words, pos="right")
