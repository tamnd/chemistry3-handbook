"""A3, Chapter 14: problem crumb."""

from _a3_14 import INK, page, rect, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-problem-crumb", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A small blue crumb lies beside a ruler with marks for each millimetre. The crumb goes from the mark 3 to the mark 5.")
def problem_crumb(c):
    page(c, FULL, 1.9)
    rect(c, 0.6, 0.6, 12.8, 2.3, tint("#EAB308", 0.75))
    for k in range(12):
        x = 1.0 + 1.0 * k
        c.segment((x, 2.3), (x, 1.75 if k % 5 else 1.5), color=INK, width=1.1)
        words(c, x, 1.25, str(k))
    words(c, 12.4, 0.88, "mm", pos="left")
    c.polygon([(4.0, 2.5), (5.8, 2.42), (6.0, 3.3), (5.75, 4.35), (4.9, 4.42), (4.05, 4.1)], fill="#3B82F6", color=INK, width=1.2)
    c.polygon([(4.3, 2.8), (5.2, 2.7), (5.4, 3.5), (4.6, 3.8)], fill="#93C5FD", color=None, layer=3)
    words(c, 6.4, 3.4, "1 mm thick", pos="right")
