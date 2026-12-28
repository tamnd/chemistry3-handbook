"""B3, Chapter 14, fig:cpr-summary. The chapter in four pictures: list, comparison, cut, mending."""

from _b3 import DNA, GREY, RNA, WRONG, page, tint
from _b3_01 import panel, words
from _b3_14 import INKS, blocks, cas9, cut, ladder, row
from chb.figlib import FULL, figure


@figure("b3-14-summary-crispr", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four panels. Remember: a list of grey repeats with coloured pieces. Compare: a guide of RNA over a strand of DNA, with GG at its end. Cut: the protein around a double strand that is cut through. Mend: two lines, one with a gap at the seam and one filled along a second DNA.")
def summary(c):
    page(c, FULL, 2.6)
    spots = ((0.08, 3.4), (6.8, 3.4), (0.08, 0.1), (6.8, 0.1))
    for (x, y), head in zip(spots, ("remember", "compare", "cut", "mend"), strict=True):
        panel(c, x, y, x + 6.55, y + 3.12, GREY, 0.98)
        words(c, x + 0.2, y + 2.82, head, "right", gap=0)
    blocks(c, 0.75, 4.75, [INKS[0], INKS[1], INKS[2]], 0.55, 1.0, 0.6, ends=0.3)
    x, p, text = 7.35, 0.42, "GACTTAGCAGG"
    row(c, x, 4.3, text, p, 0.5, fills=dict.fromkeys(range(8), tint(DNA, 0.88)) | {9: "#FDE7C8", 10: "#FDE7C8"}, line=DNA)
    row(c, x, 4.92, "GACUUAGC", p, 0.5, fills=dict.fromkeys(range(8), tint(RNA, 0.86)), line=RNA)
    words(c, x + 8 * p + 0.1, 4.92, "guide", "right", RNA)
    words(c, x + 10 * p, 4.0, "asked first", "below", "#B45309", gap=1)
    cas9(c, 3.35, 1.35, 0.6)
    ladder(c, 0.5, 3.23, 1.35, 0.42)
    ladder(c, 3.47, 6.2, 1.35, 0.42)
    cut(c, 3.35, 1.35, 0.24)
    for y, name in ((1.85, "ends joined"), (0.75, "copied")):
        ladder(c, 7.1, 8.6, y, 0.36)
        ladder(c, 8.68 if y > 1 else 9.1, 10.6, y, 0.36)
        if y > 1:
            c.segment((8.64, y - 0.3), (8.64, y + 0.3), color=WRONG, width=1.6)
        else:
            ladder(c, 8.6, 9.1, y, 0.36, colour="#047857")
        words(c, 10.85, y, name, "right", WRONG if y > 1 else "#047857")
