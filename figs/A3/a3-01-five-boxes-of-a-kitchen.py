"""A3, Chapter 1, fig:ins-kitchen. The five boxes of a thermometer and of a balance; nobody but you does the work of the selector."""

from _a3 import DISTURB, PART, PARTS, STRUT, page, tint
from chb.figlib import FULL, figure

ROWS = (("a kitchen thermometer", 3.9, ("battery", "soup", "you", "bead in the tip", "chip and screen")),
        ("a balance", 1.05, ("Earth's pull", "apple", "you", "bending strip", "chip and screen")))


@figure("a3-01-five-boxes-of-a-kitchen", size=(FULL, 2.3), kind="drawing",
        alt="Two rows of five boxes. A kitchen thermometer: battery, soup, an empty dashed box with the word you, bead in the tip, chip and screen. A "
            "balance: Earth's pull, apple, an empty dashed box with the word you, bending strip, chip and screen.")
def kitchen(c):
    page(c, FULL, 2.3)
    w, gap = 2.36, 0.33
    for name, y, words in ROWS:
        c.text((0.1, y + 1.2), STRUT + name, pos="right", gap=0)
        for k, (part, word) in enumerate(zip(PARTS, words, strict=True)):
            a, ink = 0.1 + k * (w + gap), PART[part]
            if part == "selector":
                c.rounded_rect(a, y - 0.75, a + w, y + 0.75, 0.12, color=DISTURB, width=1.3, dash="dashed", fill="white")
                c.text((a + w / 2, y + 0.3), STRUT + "no " + part, color="mutedtext")
                c.text((a + w / 2, y - 0.3), STRUT + word, color=DISTURB)
            else:
                c.rounded_rect(a, y - 0.75, a + w, y + 0.75, 0.12, color=ink, width=1.0, fill=tint(ink, 0.9))
                c.text((a + w / 2, y + 0.3), STRUT + part, color=ink)
                c.text((a + w / 2, y - 0.3), STRUT + word)
            if k:
                c.arrow((a - gap + 0.03, y), (a - 0.03, y), color="ink", width=0.9)
