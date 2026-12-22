"""F4, Chapter 11, fig:han-letter-sign. The letter against the sign of the rotation: every one of the four boxes is filled."""

from _f4_11 import PLACE, centres, letter, note, page, tint
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
# PubChem: (-)-carvone 439570, (+)-carvone 16724, (+)-limonene 440917, (+)-glyceraldehyde 79014, L-alanine 5950 (+2.4 in water). The mirror
# image of a substance has the other sign.
SHOWN = (("structures/limonene-r.yaml", "limonene", "R", "+"), ("structures/glyceraldehyde-d.yaml", "glyceraldehyde", "R", "+"),
         ("structures/carvone-r.yaml", "carvone", "R", "-"), ("structures/glyceraldehyde-l.yaml", "glyceraldehyde", "S", "-"),
         ("structures/carvone-s.yaml", "carvone", "S", "+"), ("structures/alanine-l.yaml", "alanine", "S", "+"),
         ("structures/limonene-s.yaml", "limonene", "S", "-"), ("structures/alanine-d.yaml", "alanine", "R", "-"))


@figure("f4-11-r-is-not-right", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with two rows, R and S, and two columns, light turned to the left and light turned to the right. R and left: carvone and "
            "alanine. R and right: limonene and glyceraldehyde. S and left: limonene and glyceraldehyde. S and right: carvone and alanine.")
def r_is_not_right(c):
    page(c, FULL, 2.9)
    x0, w, y0, h = 1.1, 6.1, 6.55, 3.15
    for j, (s, words) in enumerate((("-", "(−), turns light to the left"), ("+", "(+), turns light to the right"))):
        c.text((x0 + (j + 0.5) * w, 7.0), rf"\strut {words}", color=PLACE[2])
        for i, r in enumerate("RS"):
            x, y = x0 + j * w, y0 - (i + 1) * h
            c.rounded_rect(x + 0.06, y + 0.06, x + w - 0.06, y + h - 0.06, 0.12, color="muted", fill=tint(PLACE[4], 0.95), width=0.7)
            here = [t for t in SHOWN if t[2] == r and t[3] == s]
            assert len(here) == 2
            for k, (path, name, _, _) in enumerate(here):
                mol = molecules.structure(path)
                (n,) = centres(mol)
                assert letter(mol, n) == r, path
                q = x + w * (0.27 + 0.47 * k)
                skeleton(c, mol, (q, y + 1.85), 0.52)
                note(c, (q, y + 0.42), name)
    for i, r in enumerate("RS"):
        c.text((0.55, y0 - (i + 0.5) * h), rf"\textbf{{\emph{{{r}}}}}", size="Large")
