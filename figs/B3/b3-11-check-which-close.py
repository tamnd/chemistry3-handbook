"""B3, Chapter 11, fig:gtl-check-close. Four pairs of ends. Only pair 1 fits in its letters, has both free ends of the same kind and a phosphate at each 5' end. Invented for this page."""

from _b3 import note, page
from _b3_01 import words
from _b3_11 import APART, end, halves
from _b3_strand import strand, sugar
from chb.figlib import FULL, figure

P = 0.45
SITES = ((0.65, 4.75), (7.55, 4.75), (0.65, 1.15), (7.55, 1.15))


def draw(c, x, y, top, bottom, a, b, oh):
    """A piece with its letters; oh puts an OH group in the place of the phosphate at the free 5' end: "top" at the left of the upper strand, "bottom" at the right of the lower one."""
    if bottom:
        strand(c, x + b * P, y, bottom, True, "right", P, ends=False, width=0.37)
        end(c, x + b * P - 0.14, y, "3", "left")
        if oh != "bottom":
            end(c, x + (b + len(bottom) - 0.5) * P + 0.1, y, "5", "right")
    if top:
        strand(c, x + a * P, y + APART, top, False, "left", P, ends=False, width=0.37)
        if oh != "top":
            end(c, x + (a - 0.5) * P - 0.1, y + APART, "5", "left")
        end(c, x + (a + len(top) - 1) * P + 0.14, y + APART, "3", "right")
    if oh:
        m, v = (x + (b + len(bottom) - 0.5) * P, y) if oh == "bottom" else (x + (a - 0.5) * P, y + APART)
        s = 1 if oh == "bottom" else -1
        c.polygon([(m - 0.17, v - 0.17), (m + 0.17, v - 0.17), (m + 0.17, v + 0.17), (m - 0.17, v + 0.17)], fill="white", color=None)
        words(c, m - s * 0.1, v, "OH", "right" if s > 0 else "left")
        sugar(c, m - s * P / 2, v)


@figure("b3-11-check-which-close", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Four pairs of ends that face each other. 1: left G above and CTTAA below, right AATTG above and C below. 2: left with free AATT, right with free GATC. 3: left and right with free AATT, and OH in the place of the phosphate at both 5 prime ends. 4: both free ends belong to the lower strand.")
def close(c):
    page(c, FULL, 2.95)
    eco = halves("GAATTC", 1)
    pairs = ((eco[0], halves("CAATTG", 1)[1], ""), (eco[0], halves("GGATCC", 1)[1], ""), (*eco, "x"), (eco[0], ("C", "TTAAG", 4, 0), ""))
    for j, (one, two, oh) in enumerate(pairs):
        x, y = SITES[j]
        words(c, x - 0.5, y + APART + 0.6, rf"\textbf{{{j + 1}}}", "right")
        draw(c, x, y, *one, "bottom" if oh else "")
        draw(c, x + 3.2 - (P if j < 3 else 0), y, *two, "top" if oh else "")
    note(c, 13.35, 0.3)
