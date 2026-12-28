"""Q2, Chapter 10, fig:irn-sentence. A poor and a good sentence about one calculation."""

from _q2_10 import EXACT, FULL, GRADIENT, lines, page, rect, words

from chb.figlib import figure

POOR = ("\u201cThe computed spectrum agrees very well with the measured one,", "so the structure is proved.\u201d")
GOOD = ("\u201cWith METHOD/SET and a line through N known molecules,", "candidate A misses the measured shifts by a ppm at most, and B by b.",
        "On the known molecules the largest miss is c. Of these two", "candidates we name A. We tried no others.\u201d")


@figure("q2-10-sentence-for-the-report", size=(FULL, 2.7), kind="drawing",
        alt="Two boxes. The poor sentence says that the computed spectrum agrees very well with the measured one, so the structure is proved. The good one names "
            "the method, the set and the line, gives the misfit of both candidates and the largest miss on known molecules, and says that no others were tried.")
def fig(c):
    page(c, FULL, 2.7)
    for y, h, hue, head, lines in ((4.65, 2.0, EXACT, "poor", POOR), (0.35, 3.8, GRADIENT, "good", GOOD)):
        rect(c, 0.2, y, 13.4, y + h, color=hue, fill=hue, k=0.94, width=1.0)
        words(c, 0.45, y + h - 0.42, head, color=hue, pos="right")
        for i, s in enumerate(lines):
            words(c, 0.7 if i == 0 else 0.85, y + h - 1.0 - 0.7 * i, s, pos="right")
