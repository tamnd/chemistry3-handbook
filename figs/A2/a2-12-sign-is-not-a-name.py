"""A2, Chapter 12, fig:hnd-sign. A letter and a sign for four substances: every one of the four boxes is filled."""

from _a2_12 import FULL, GREY, LIGHT, draw, figure, letter, page, record, star, tint, words

# PubChem: (+)-glyceraldehyde 79014, (-)-carvone 439570, (-)-limonene 439250, L-alanine 5950 (+2.4 degrees in water)
SHOWN = {("R", 0): ("carvone-r", "carvone", 5), ("R", 1): ("glyceraldehyde-d", "glyceraldehyde", 3), ("S", 0): ("limonene-s", "limonene", 5),
         ("S", 1): ("alanine-l", "alanine", 2)}


@figure("a2-12-sign-is-not-a-name", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A table with two rows, R and S, and two columns, light turned to the left and light turned to the right. R and left: carvone. R and right: glyceraldehyde. "
            "S and left: limonene. S and right: alanine.")
def sign_table(c):
    page(c, FULL, 2.95)
    x0, w, y0, h = 1.1, 6.15, 6.75, 3.3
    for j, t in enumerate(("(−), light to the left", "(+), light to the right")):
        words(c, x0 + (j + 0.5) * w, 7.12, t, LIGHT)
    for i, r in enumerate("RS"):
        words(c, 0.5, y0 - (i + 0.5) * h, rf"\emph{{{r}}}", size="Large")
        for j in range(2):
            name, label, n = SHOWN[r, j]
            x, y = x0 + j * w, y0 - (i + 1) * h
            c.rounded_rect(x + 0.06, y + 0.06, x + w - 0.06, y + h - 0.06, 0.12, color="muted", fill=tint(GREY, 0.95), width=0.7)
            mol = record(name)
            assert letter(mol, n) == r
            d = draw(c, mol, x + w * 0.56, y + (1.72 if name == "limonene-s" else 1.85), 0.6 if name == "limonene-s" else 0.72, turn=90 if name == "limonene-s" else 0)
            star(c, d.atom(n), 0.22)
            words(c, x + 0.3, y + 0.42, label, pos="right")
