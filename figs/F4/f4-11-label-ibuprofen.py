"""F4, Chapter 11, fig:han-two-packages. Ibuprofen is both hands in equal numbers, dexibuprofen is one."""

from _f4_11 import BAD, GOOD, card, letter, molecules, page
from _f4_skel import skeleton

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-11-label-ibuprofen", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two packages. The first says ibuprofen, and ten discs beside it are half R and half S. The second says dexibuprofen, and all ten discs are "
            "S. Below stand the two molecules, (R)-ibuprofen and (S)-ibuprofen.")
def label_ibuprofen(c):
    page(c, FULL, 2.75)
    for x, name, row in ((0.2, "Ibuprofen", "RSSRRSRSSR"), (6.9, "Dexibuprofen", "SSSSSSSSSS")):
        assert row.count("R") in (0, 5) and len(row) == 10
        card(c, x, 4.2, x + 6.2, 6.7)
        c.text((x + 0.3, 6.1), name, pos="right", gap=0, size="Large")
        for k, s in enumerate(row):
            p = (x + 0.65 + 0.545 * k, 5.0)
            c.circle(p, 0.23, n=40, fill=GOOD if s == "R" else BAD, color="white", width=0.6)
            c.text(p, rf"\emph{{{s}}}", color="white", size="small")
    for x, path, s, col in ((3.3, "structures/ibuprofen-r.yaml", "R", GOOD), (10.0, "structures/ibuprofen-s.yaml", "S", BAD)):
        mol = molecules.structure(path)
        assert letter(mol, 9) == s
        skeleton(c, mol, (x, 2.2), 0.68)
        c.text((x, 0.4), rf"\strut (\emph{{{s}}})-ibuprofen", color=col)
