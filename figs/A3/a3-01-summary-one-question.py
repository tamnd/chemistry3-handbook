"""A3, Chapter 1, fig:ins-one-question. The question of the volume on a card."""

from _a3 import DISTURB, PART, PARTS, STRUT, dot, page, tint
from chb.figlib import FULL, figure


@figure("a3-01-summary-one-question", size=(FULL, 1.75), kind="drawing",
        alt="A card with the words: What would the instrument show if the substance were not there? Under them the five boxes in a row, and in the box of the sample "
            "stands an open ring in the place of the substance.")
def question(c):
    page(c, FULL, 1.75)
    c.rounded_rect(0.6, 0.15, 12.86, 4.25, 0.25, color=DISTURB, width=1.4, fill=tint(DISTURB, 0.95))
    c.text((6.73, 3.5), STRUT + "What would the instrument show")
    c.text((6.73, 2.9), STRUT + "if the substance were not there?")
    w, gap = 1.95, 0.35
    for k, p in enumerate(PARTS):
        a = 1.03 + k * (w + gap)
        c.rounded_rect(a, 0.65, a + w, 1.95, 0.1, color=PART[p], width=0.9, fill="white")
        c.text((a + w / 2, 1.58 if p == "sample" else 1.3), STRUT + p, color=PART[p])
        if p == "sample":
            dot(c, a + w / 2, 1.03, "blank", 0.16)
        if k:
            c.arrow((a - gap + 0.03, 1.3), (a - 0.03, 1.3), color="ink", width=0.9)
