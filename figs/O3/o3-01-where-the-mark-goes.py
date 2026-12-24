"""O3, Chapter 1: where the mark goes."""

from _o3_01 import ACID_ION, ALCOHOL, ESTER, FLAT, IN, MODELS, R3, frame, general, heavy, page, tag, way, words

from chb.figlib import FULL, figure


@figure("o3-01-where-the-mark-goes", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="Two rows. Model A: the bond between the carbon atom of the C=O and the oxygen atom beside the ethyl group is dashed. "
            "The heavy oxygen of the hydroxide is in the ethanoate, and the ethanol has none. Model B: the bond between this oxygen "
            "atom and the CH2 group is dashed. The heavy oxygen is in the ethanol, and the ethanoate has none.")
def where_the_mark_goes(c):
    page(c, FULL, 2.95)
    for letter, y, cut in (("A", 5.55, (4, 6)), ("B", 1.9, (7, 6))):
        frame(c, 0.12, y - 1.7, 13.47, y + 1.75, MODELS[letter], 0.95)
        tag(c, letter, 0.6, y + 1.25)
        d, at = general(c, ESTER, FLAT, 1.0, y, bond=0.88, dashed=cut)
        words(c, 4.65, y, "+")
        e, on = general(c, "[OH-:2]", {2: (0, 0)}, 5.0, y, colours={2: IN})
        heavy(c, on(2), side=(-0.08, 0.45))
        way(c, 6.35, y, 1.0)
        f, at = general(c, ACID_ION, FLAT, 7.85, y, bond=0.88, colours={6: IN if letter == "A" else "ink"})
        words(c, 10.35, y, "+")
        g, on = general(c, ALCOHOL, {6: (0, -0.25), 7: (R3, 0.25), 8: (2 * R3, -0.25)}, 10.75, y, bond=0.88, colours={6: "ink" if letter == "A" else IN})
        heavy(c, at(6) if letter == "A" else on(6), side=(0.05, -0.45))
