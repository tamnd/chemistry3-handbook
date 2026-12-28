"""T4, Chapter 2, fig:fed-naphtha-comes-apart. One tonne of naphtha in a cracker comes apart into six streams."""

from _t4_02 import CRACKER, ENERGY, FULL, GREY, MASS, band, figure, page, split, words

NEXT = {"ethene": "the tree of ethene", "propene": "the tree of propene", "four carbon atoms": "rubber for tyres", "methane": "burned in the furnace", "hydrogen": "used in the plant next door",
        "liquids, with benzene": "polystyrene, nylon, petrol, heavy oil"}


@figure("t4-02-naphtha-comes-apart", size=(FULL, 3.1), kind="drawing",
        alt="A trunk of 1000 kilograms of naphtha comes apart into ethene 310, propene 160, molecules with four carbon atoms 90, methane 170, hydrogen 20 and liquids with benzene 250. Behind each stands what "
            "becomes of it.")
def views(c):
    page(c, FULL, 3.1)
    s = 4.0 / 100
    band(c, (0.3, 4.0), (2.5, 4.0), 4.0, k=0.4)
    words(c, 1.4, 4.0, ["naphtha", "1000 kg"], colour="#FFFFFF")
    names = list(CRACKER)
    ys = (6.75, 5.3, 4.25, 3.25, 2.25, 1.1)
    colours = [MASS, MASS, MASS, ENERGY, GREY, "#7C4A2D"]
    split(c, 2.5, 4.0, s, [CRACKER[n] for n in names], 5.9, ys, colours=colours)
    for n, y in zip(names, ys, strict=True):
        words(c, 6.1, y + 0.2, f"{n}: {10 * CRACKER[n]} kg", pos="right")
        words(c, 6.1, y - 0.22, NEXT[n], pos="right", colour="mutedtext")
