"""T6, Chapter 10, section 7. An axis for the four times of the lab."""

# names
import math

from _t6 import A, B, GREY, WRONG, mark, page, plot, says, words

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("t6-10-lab-four-times", size=(FULL, H), kind="graph",
        alt="An axis of time from 10 seconds to 10000 seconds, each step ten times longer. Four empty rows are named D, B, C and A. In row D a square stands at 22 seconds and in row B a square at 600 seconds. The rows C and A have no square.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (3.2, 1.6, 12.4, 6.9), (1, 4), (0, 4), (1, 2, 3, 4), (), "time until no crystal is left, s", "", tick=lambda v: str(10 ** round(v)))
    for k, (name, t) in enumerate((("A  lump, still", None), ("C  grains, still", None), ("B  lump, stirred", 600), ("D  grains, stirred", 22))):
        y = at(1, 0.55 + 0.95 * k)[1]
        c.segment((3.2, y), (12.4, y), color=GREY, width=0.8, dash="dotted")
        words(c, 3.0, y, name, pos="left")
        if t:
            mark(c, at(math.log10(t), 0)[0], y, B, r=0.12)
            words(c, at(math.log10(t), 0)[0] + (-0.3 if t > 100 else 0.3), y + 0.28, f"model: {t} s", pos="left" if t > 100 else "right", colour="mutedtext")
    x = at(math.log10(1200), 0)[0]
    c.segment((x, 1.6), (x, 6.9), color=WRONG, width=1.1, dash="dashed")
    words(c, x, 7.15, "stop here, 20 minutes", colour="mutedtext")
    says(c, 13.35, 0.35, "computed, with room for your times")
