"""O2, Chapter 5, fig:acy-check-link. Three chains for the pencil: mark the links, and box the units."""

from _o2_05 import dots, general, page, words, zig

from chb.figlib import FULL, figure

H = 3.5
CHAINS = (("1", ["C", "O", "CM", "CO", "O", "CM", "CO", "O", "CM", "CO", "C"]),
          ("2", ["C", "N", "C", "CO", "N", "CM", "CO", "N", "C", "CO", "N", "CM", "CO", "C"]),
          ("3", ["C", "O", "C", "C", "C", "C", "O", "CO", "P", "CO", "O", "C"]))


@figure("o2-05-check-mark-the-link", size=(FULL, H), aspect="auto", kind="structure",
        alt="Pieces of three chains, with dots on both sides. One: oxygen, a carbon atom with a CH3 branch, C=O, and this three times. Two: NH, CH2, C=O, NH, a carbon atom with a "
            "CH3 branch, C=O, and this twice. Three: oxygen, four CH2 groups, oxygen, C=O, a benzene ring, C=O, oxygen.")
def chains(c):
    page(c, FULL, H)
    for (n, tokens), y in zip(CHAINS, (7.75, 5.25, 2.6), strict=True):
        smiles, xy, groups = zig(tokens, up=n != "3")
        ends = (groups[0][0], groups[-1][0])
        _, at = general(c, smiles, xy, 1.6, y, {e: "" for e in ends}, bond=0.8, anchor=ends[0])
        dots(c, at(ends[0]), -1)
        dots(c, at(ends[1]), 1)
        words(c, 0.4, y, r"\textbf{" + n + "}")
