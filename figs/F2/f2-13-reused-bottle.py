"""F2, Chapter 13, fig:was-reused. An empty bottle that becomes a waste bottle: the old label goes first."""

from _f2_01 import HOT
from _f2_13 import GOOD, SOLVENT, STEEL, words

from chb.figlib import FULL, figure

COLOURS = "real"


def bottle(c, x, y, w=1.9, h=3.5):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.7 * h), (x + 0.2 * w, y + 0.85 * h), (x + 0.2 * w, y + 0.93 * h), (x - 0.2 * w, y + 0.93 * h), (x - 0.2 * w, y + 0.85 * h),
            (x - w / 2, y + 0.7 * h)], closed=True, fill="#F3E3CF", width=1.2)
    c.rounded_rect(x - 0.25 * w, y + 0.9 * h, x + 0.25 * w, y + 1.02 * h, 0.05, fill=STEEL, color=None)


@figure("f2-13-reused-bottle", size=(FULL, 2.3), kind="drawing",
        alt="Three brown bottles. (a) An empty bottle with the label methanol. (b) The same bottle with a waste label stuck beside the old one, so that two names stand on it; it has a "
            "cross. (c) The old label is gone, and only the waste label is on the bottle; it has a tick.")
def reused(c):
    c.view(0, 13.4, 0.3, 5.4)
    c.segment((0.3, 1.55), (13.1, 1.55), width=1.0)
    for i, x in enumerate((2.2, 6.7, 11.2)):
        bottle(c, x, 1.6)
        if i < 2:
            y = 2.3 if i == 0 else 3.05
            c.rounded_rect(x - 0.82, y, x + 0.82, y + 0.75, 0.04, fill="white", width=0.8)
            words(c, x, y + 0.38, "methanol")
        if i:
            y = 1.75 if i == 1 else 2.1
            c.rounded_rect(x - 0.82, y, x + 0.82, y + 1.15, 0.04, fill="white", color=SOLVENT, width=1.1)
            words(c, x, y + 0.77, ["waste:", "acetone"], color=SOLVENT, step=0.4)
    words(c, 2.2, 1.05, ["(a) empty,", "with its old name"], step=0.42)
    words(c, 6.7, 1.05, ["(b) two names:", "which one is true?"], step=0.42, color=HOT)
    words(c, 11.2, 1.05, ["(c) one bottle,", "one name"], step=0.42, color=GOOD)
    c.path([(8.2, 4.9), (8.7, 4.4)], color=HOT, width=2.4)
    c.path([(8.2, 4.4), (8.7, 4.9)], color=HOT, width=2.4)
    c.path([(12.6, 4.65), (12.8, 4.4), (13.2, 5.0)], color=GOOD, width=2.4)
