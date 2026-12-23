"""S14, Chapter 1, fig:tie-lab-paper. One flat magnet, sheets of paper under it, and a chain of clips."""

from _s14_01 import tint

from chb.figlib import WIDE, figure

GREY = "#4B5563"


def clip(c, x, y, h=0.62, w=0.2):
    """A paper clip with its upper end at (x, y)."""
    c.rounded_rect(x - w / 2, y - h, x + w / 2, y, 0.09, color=GREY, width=1.0)
    c.path([(x - w / 4, y - 0.18), (x - w / 4, y - h + 0.14), (x + w / 4, y - h + 0.14), (x + w / 4, y - 0.1)], color=GREY, width=0.8)


@figure("s14-01-lab-paper-between", size=(WIDE, 1.65), kind="apparatus",
        alt="On the left a flat magnet with three paper clips in a chain under it. On the right the same magnet with four sheets of paper "
            "under it, and only one clip hangs from the paper.")
def lab(c):
    c.view(0, 2.54 * WIDE, 0.75, 0.75 + 2.54 * 1.65)
    for x, sheets, clips in ((2.6, 0, 3), (7.9, 4, 1)):
        c.path([(x - 1.0, 3.7), (x + 1.0, 3.7), (x + 1.0, 4.15), (x - 1.0, 4.15)], closed=True, color=GREY, width=1.0, fill=tint(GREY, 0.55))
        for k in range(sheets):
            y = 3.62 - 0.09 * k
            c.segment((x - 1.5, y), (x + 1.5, y), color="#B45309", width=1.0)
        top = 3.68 - 0.09 * sheets - (0.02 if sheets else 0)
        for k in range(clips):
            clip(c, x, top - 0.58 * k)
        c.text((x, 1.15), f"{sheets or 'no'} sheets" if sheets != 1 else "1 sheet", pos="center")
    c.text((2.6, 4.2), "flat magnet", pos="above")
    c.text((7.9 + 1.55, 3.5), "paper", pos="right", color="#B45309")
    c.text((2.6 + 0.25, 2.5), "chain of clips", pos="right")
