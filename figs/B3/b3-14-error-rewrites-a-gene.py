"""B3, Chapter 14, fig:cpr-error. The pen of the word "rewrite", crossed out, and the cut."""

from _b3 import DNA, EDGE, RIGHT, WRONG, cross, hook, page, tint
from _b3_01 import panel, words
from _b3_14 import cas9, cut, ladder, row
from chb.figlib import FULL, figure


@figure("b3-14-error-rewrites-a-gene", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Two panels. Left, with a red cross: a pen writes a red letter into a row of letters. Right, with a green hook: the protein with its two halves around a double strand that is cut through.")
def error(c):
    page(c, FULL, 2.0)
    panel(c, 0.08, 0.1, 6.63, 4.95, WRONG, 0.97)
    panel(c, 6.8, 0.1, 13.35, 4.95, RIGHT, 0.97)
    row(c, 0.95, 1.75, "GATTACATGCCA", 0.4, 0.5, fills=dict.fromkeys(range(12), tint(DNA, 0.88)) | {6: tint(WRONG, 0.6)}, line=DNA)
    x, y = 0.95 + 6.5 * 0.4, 2.05
    c.polygon([(x, y), (x + 0.12, y + 0.42), (x + 1.55, y + 2.05), (x + 1.85, y + 1.8), (x + 0.4, y + 0.18)], fill=tint(EDGE, 0.75), color=EDGE, width=1.2)
    c.polygon([(x, y), (x + 0.12, y + 0.42), (x + 0.4, y + 0.18)], fill=EDGE, color=EDGE, width=1.0)
    cross(c, 0.65, 4.45, 0.2)
    words(c, 3.35, 0.65, "a pen that writes a better letter", colour=WRONG)
    mid, y = 10.07, 2.65
    cas9(c, mid, y, 0.8)
    ladder(c, 7.1, mid - 0.13, y)
    ladder(c, mid + 0.13, 13.05, y)
    cut(c, mid, y, 0.27)
    hook(c, 7.3, 4.45, 0.22)
    words(c, mid, 0.55, "one cut, and no letter has changed", colour=RIGHT)
