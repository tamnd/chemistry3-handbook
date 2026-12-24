"""O2, Chapter 5, fig:acy-check-line. A line of powers of ten in seconds with three marks to read."""

import math

from _o2_05 import page, scale, words

from chb.figlib import FULL, figure

H = 1.15
MARKS = (("A", 3e6), ("B", 1.2e11), ("C", 5e4))


@figure("o2-05-check-read-the-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line with a mark for each power of ten, from one second to ten to the power 13 seconds. Three marks: C a little below 10 to the 5, A between 10 to the 6 and 10 to "
            "the 7, B a little above 10 to the 11.")
def line(c):
    page(c, FULL, H)
    y = 1.35
    at = scale(c, 0.5, 12.9, y, 0, 13, [(e, f"$10^{{{e}}}$") for e in range(0, 14)])
    for letter, t in MARKS:
        x = at(math.log10(t))
        c.point((x, y), color="accent", r=2.8)
        c.segment((x, y), (x, y + 0.55), color="accent", width=1.1)
        words(c, x, y + 0.85, r"\textbf{" + letter + "}", "accent")
    words(c, 13.3, 0.35, "half-life in seconds", "muted", "left")
