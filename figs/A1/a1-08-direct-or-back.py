"""A1, Chapter 8, fig:rdx-direct-or-back. The two plans for a quarter of a tablet as bars, in millimoles of electrons."""

from _a1_08 import ANALYTE, IODINE, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure

H = 2.5
VITAMIN = 2 * 500 / 176.12 / 4                         # mmol of electrons from a quarter of the tablet
IODINE_IN = 2 * 50.00 * 0.0250                         # mmol of electrons that the measured iodine can take
LEFT = IODINE_IN - VITAMIN
assert (round(VITAMIN, 2), IODINE_IN, round(LEFT, 2)) == (1.42, 2.5, 1.08)
UNIT = 1.95                                            # cm for 1 mmol


def bar(c, x, y, n, colour, words):
    c.polygon([(x, y - 0.3), (x + UNIT * n, y - 0.3), (x + UNIT * n, y + 0.3), (x, y + 0.3)], fill=tint(colour, 0.72), color=colour, width=1.1)
    c.text((x + UNIT * n / 2, y), STRUT + words, color=colour)


@figure("a1-08-direct-or-back", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two plans as bars. Straight on: a bar of 1.42 for the vitamin and a bar of the same length for iodine from the burette. There and back: a bar of 2.50 for "
            "the iodine that goes in at once, and under it a bar of 1.42 for the vitamin with a bar of 1.08 for thiosulfate.")
def plans(c):
    page(c, FULL, H)
    for x0, x1, head, foot in ((0.1, 5.2, "straight on", "one solution, one reading"), (5.6, 13.36, "there and back", "the vitamin is the difference")):
        c.path([(x0, 0.95), (x1, 0.95), (x1, 5.6), (x0, 5.6)], closed=True, color="light", width=0.9, layer=0)
        c.text(((x0 + x1) / 2, 5.95), STRUT + head)
        c.text(((x0 + x1) / 2, 0.55), STRUT + foot, color="mutedtext")
    a, b = 1.25, 7.0
    bar(c, a, 4.2, VITAMIN, IODINE, "iodine 1.42")
    bar(c, a, 2.5, VITAMIN, ANALYTE, "vitamin 1.42")
    bar(c, b, 4.2, IODINE_IN, IODINE, "iodine, all at once 2.50")
    bar(c, b, 2.5, VITAMIN, ANALYTE, "vitamin 1.42")
    bar(c, b + UNIT * VITAMIN, 2.5, LEFT, TITRANT, "back 1.08")
    for x in (a, a + UNIT * VITAMIN, b, b + UNIT * IODINE_IN):
        c.segment((x, 1.95), (x, 4.75), color="muted", width=0.7, dash="dashed")
    c.text((a + UNIT * VITAMIN / 2, 5.05), STRUT + "from the burette", color="mutedtext")
    c.text((b + UNIT * (VITAMIN + LEFT / 2), 1.65), STRUT + "from the burette", color="mutedtext")
    c.text((a, 1.35), STRUT + "in mmol of electrons", pos="right", color="mutedtext")
