"""O2, Chapter 7, fig:ald-check-cut. Three molecules to take apart."""

from _o2_07 import FULL, chain, fields, figure, page, panel, tag

H = 1.35


@figure("o2-07-check-cut-three", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields. A: an aldehyde with four carbon atoms in a row, a methyl branch beside CHO and an OH at the next carbon atom. B: a ketone with a C=C beside the C=O and two methyl groups at the far end of the C=C. C: an aldehyde with an OH at the second carbon atom from CHO, and three methyl groups at the next one.")
def draw(c):
    page(c, FULL, H)
    for b, letter, text in zip(fields(c, 2.54 * H, 1, 3), "ABC", ("C C(O) | C(C) C(=O)", "C C(C) # C C(=O) C", "C C(C)(C) C(O) | C C(=O)"), strict=True):
        panel(c, *b)
        tag(c, letter, b[0] + 0.35, b[3] - 0.38)
        chain(c, text, (b[0] + b[2]) / 2 + 0.1, 1.55, 0.76, shade=False, new=False)
