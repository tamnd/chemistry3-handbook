"""M3, Chapter 4, section 4. Lines of force in a plate without a hole, with a round hole and with a slit."""

# names
from _crack import edge, force_lines, plate
from _m3 import CRACK, PULL, arrow, dot, page, says, words

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("m3-04-lines-of-force-round-a-hole", size=(FULL, H), kind="drawing",
        alt="Three plates that are pulled up and down, each with twelve lines of force. In the plate without a hole the lines are straight and evenly spaced. In the plate with a round hole they go round it and crowd at its left and right side. In the plate with a slit of the same width, across the pull, they turn sharply round the two ends and crowd there much more. Below stand the factors at the edge: 1, 3 and 21.")
def lines(c):
    page(c, FULL, H)
    s, top, bottom = 2.54 * FULL / 3, 7.0, 1.6
    y = (top + bottom) / 2
    for k, (name, a, b, factor) in enumerate((("no hole", 0, 0, "1"), ("a round hole", 0.6, 0.6, "3"), ("a slit just as wide", 0.6, 0.06, "21"))):
        x, w = s * (k + 0.5), 3.3
        plate(c, x - w / 2 - 0.3, bottom, x + w / 2 + 0.3, top)
        if a:
            force_lines(c, x, y, w, top - bottom, a, b)
            for side in (-1, 1):
                dot(c, x + side * (a + 0.04), y, colour=CRACK, r=0.07)
        else:
            for i in range(12):
                u = x - w / 2 + (i + 0.5) * w / 12
                c.segment((u, bottom), (u, top), color=PULL, width=1.1)
        for sign, v in ((1, top), (-1, bottom)):
            for u in (-1.1, 0, 1.1):
                arrow(c, x + u, v + 0.08 * sign, x + u, v + 0.55 * sign, width=1.8)
        words(c, x, 0.72, name)
        words(c, x, 8.0, f"at the edge {factor} times" if a else "the same everywhere", colour=CRACK if a else "mutedtext")
    says(c, 13.35, 0.2, "computed, for a plate much wider than the hole")
