"""F4, Chapter 11, fig:han-none. Ethanol, glycerol and citric acid have no centre: two groups are always equal."""

from _f4_11 import centres, note, page
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
ARMS = {"glycerol": (1, 2, 5, 6), "citric-acid": (1, 2, 3, 4, 10, 11, 12, 13)}       # the two equal arms


@figure("f4-11-no-centre", size=(FULL, 1.75), kind="structure",
        alt="Skeletal formulas of ethanol, glycerol and citric acid. In glycerol and in citric acid the two equal arms of the middle "
            "carbon lie on a light band.")
def no_centre(c):
    page(c, FULL, 1.75)
    for path, x, words, lit in (("structures/ethanol.yaml", 1.7, "ethanol", ()), ("structures/glycerol.yaml", 5.8, "glycerol", ARMS["glycerol"]),
                                ("structures/citric-acid.yaml", 10.8, "citric acid", ARMS["citric-acid"])):
        mol = molecules.structure(path)
        assert centres(mol) == []
        skeleton(c, mol, (x, 2.5), 0.72, highlight=lit)
        note(c, (x, 0.35), words)
