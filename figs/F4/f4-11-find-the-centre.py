"""F4, Chapter 11, fig:han-find. Limonene, menthol, lactic acid and ibuprofen with their centres marked."""

from _f4_11 import GOOD, centres, note, page
from _f4_skel import dots, skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-11-find-the-centre", size=(FULL, 1.75), kind="structure",
        alt="Skeletal formulas of limonene with one centre, menthol with three, lactic acid with one and ibuprofen with one. A dot marks "
            "each centre.")
def find_the_centre(c):
    page(c, FULL, 1.75)
    for path, x, words, want in (("structures/limonene.yaml", 1.6, "limonene", 1), ("structures/menthol.yaml", 4.8, "menthol", 3),
                                 ("structures/lactic-acid.yaml", 7.75, "lactic acid", 1), ("structures/ibuprofen.yaml", 11.1, "ibuprofen", 1)):
        mol = molecules.structure(path)
        found = centres(mol)
        assert len(found) == want, (path, found)
        dots(c, skeleton(c, mol, (x, 2.55), 0.62), found, GOOD, 0.13)
        note(c, (x, 0.35), words)
