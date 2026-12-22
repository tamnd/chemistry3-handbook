"""F4, Chapter 11, fig:han-aspartame. Aspartame and its two centres."""

from _f4_11 import GOOD, centres, letter, molecules, note, page
from _f4_skel import dots, skeleton

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-11-sweetener", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="The skeletal formula of aspartame with wedges. A dot marks each of its two centres, and both are S. A line of text says that the molecule "
            "turns light to the right in formic acid and to the left in hydrochloric acid.")
def sweetener(c):
    page(c, FULL, 1.75)
    mol = molecules.structure("structures/aspartame.yaml")
    two = centres(mol)
    assert [letter(mol, n) for n in two] == ["S", "S"]
    d = skeleton(c, mol, (4.6, 2.2), 0.72)
    dots(c, d, two, GOOD, 0.12)
    for n, up in zip(two, (0.32, -0.34)):
        x, y = d.atom(n)
        c.text((x, y + up), r"\emph{S}", color=GOOD)
    for y, a, b in ((3.0, "in formic acid", "+14.5° to +16.5°"), (1.5, "in hydrochloric acid", "−2.3°")):
        c.text((11.2, y + 0.22), rf"\strut {a}", color="mutedtext", size="small")
        c.text((11.2, y - 0.25), rf"\strut {b}")
