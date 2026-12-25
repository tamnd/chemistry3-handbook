"""M1, Chapter 13, fig:hrd-cup-in-boiling-water. What the rule foretells for five plastics in water of 100 degrees Celsius."""

from _m1_13 import BACK, CRYSTAL, LOOSE, RIGHT, WRONG, cup, lines, page, words

from chb.figlib import FULL, figure


ROWS = [("polypropylene", 0, 163, True), ("nylon 6", 47, 217, True), ("polystyrene", 95, None, False), ("PET, few crystals", 70, None, False), ("PET, many crystals", 70, 249, True)]
assert all((m is not None and m > 100) == keeps and g < 100 for _, g, m, keeps in ROWS)


def sunk(c, x, y):
    """A cup that has sunk together, with the middle of its floor at (x, y)."""
    c.path([(x - 0.75, y), (x - 0.62, y + 0.35), (x - 0.72, y + 0.55), (x - 0.3, y + 0.48), (x, y + 0.6), (x + 0.4, y + 0.42), (x + 0.75, y + 0.55), (x + 0.6, y + 0.25), (x + 0.72, y)],
           closed=True, fill="#E8ECF3", color="#475569", width=1.2)


@figure("m1-13-cup-in-boiling-water", size=(FULL, 2.6), kind="drawing",
        alt="Five columns. Polypropylene, nylon 6 and PET with many crystals pass their glass transition, but their crystals last, and the cup keeps its shape. Polystyrene and PET with few crystals pass their "
            "transition and have no crystals that hold them, and the cup has sunk together.")
def hot(c):
    page(c, FULL, 2.6)
    c.polygon([(2.6, 3.0), (13.4, 3.0), (13.4, 5.3), (2.6, 5.3)], fill="#E3EDFB", color=None, layer=BACK)
    words(c, 0.1, 4.2, "in water of", pos="right")
    words(c, 0.1, 3.75, "100 °C", pos="right")
    words(c, 0.1, 2.3, "tangle", LOOSE, "right")
    words(c, 0.1, 1.55, "crystals", CRYSTAL, "right")
    words(c, 0.1, 0.8, "shape", pos="right")
    for k, (name, _, melt, keeps) in enumerate(ROWS):
        x = 3.7 + 2.16 * k
        two = name.split(", ") if ", " in name else [name]
        lines(c, x, 5.95, two)
        if keeps:
            cup(c, x, 3.3, 1.45)
        else:
            sunk(c, x, 3.3)
        words(c, x, 2.3, "soft", LOOSE)
        words(c, x, 1.55, "last" if melt else "none or few", CRYSTAL)
        words(c, x, 0.8, "stays" if keeps else "goes", RIGHT if keeps else WRONG)
