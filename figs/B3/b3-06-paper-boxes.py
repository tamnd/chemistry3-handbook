"""B3, Chapter 6, fig:trx-paper-boxes. The page of the paper lab with 600 invented letters, and the strip with its two boxes at the same pitch."""

from _b3 import page, tint
from _b3_01 import words
from _b3_06 import LEFT, MACHINE, PAGE, RIGHT_BOX, SIGMA, mono
from chb.figlib import FULL, figure


@figure("b3-06-paper-boxes", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A page with twelve numbered lines of fifty letters A, C, G and T. Below it a strip of paper with 29 marks. T T G A C A stands at the first six marks and T A T A A T at the last six, and the seventeen marks between are empty.")
def paper_boxes(c):
    page(c, FULL, 3.4)
    p = 0.248
    for k, row in enumerate(PAGE):
        y = 8.2 - 0.54 * k
        words(c, 0.75, y, str(k + 1), "left", "mutedtext", size="footnotesize")
        mono(c, 1.1, y, row, p, size="footnotesize")
    y = 0.95
    c.rounded_rect(1.1 - 0.2, y - 0.35, 1.1 + 28 * p + 0.2, y + 0.35, 0.05, fill="#FBFAF5", color="#94A3B8", width=0.9)
    for text, first, ink in ((LEFT, 0, SIGMA), (RIGHT_BOX, 23, MACHINE)):
        c.rounded_rect(1.1 + first * p - 0.13, y - 0.28, 1.1 + (first + 5) * p + 0.13, y + 0.22, 0.04, fill=tint(ink, 0.8), color=None)
        mono(c, 1.1 + first * p, y - 0.04, text, p, {j: ink for j in range(6)}, size="footnotesize")
    for k in range(29):
        c.segment((1.1 + k * p, y + 0.35), (1.1 + k * p, y + 0.23), color="ink", width=0.7)
    words(c, 8.6, y, "the strip: 6, 17 and 6 marks", "right")
