"""T6, Chapter 4, opening. A vessel that keeps its heat, in three views."""

# names
import math

from _t6 import GREY, MADE, MARK, STEEL, mol, page, panel, rect, tint, words
from _vessels import batch

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-04-three-views-heat", size=(FULL, H), kind="three-views",
        alt="Three views of a vessel that keeps its heat. What you see: a pot under a thick cover, and the thermometer goes up. What the molecules do: a violet A becomes a ringed B, and the neighbours of the new B move faster. What the symbols say: T equals T zero plus X times the rise of the whole reaction.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    rect(c, 0.75, 1.75, 3.25, 4.75, colour=STEEL, width=1.0, fill=tint(STEEL, 0.75))
    batch(c, 2.0, 2.0, w=1.8, h=2.0, stir=False)
    c.path([(2.75, 2.7), (2.75, 6.1)], color="ink", width=5.0)
    c.path([(2.75, 2.7), (2.75, 6.1)], color="#ffffff", width=3.4)
    c.path([(2.75, 2.7), (2.75, 5.3)], color=MADE, width=2.6)
    c.arrow((3.35, 4.9), (3.35, 5.9), color=MADE, width=1.8)
    words(c, 2.25, 0.75, ["It gets warm,", "and nobody heats it."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    mol(c, 5.35, 5.6, "A", 0.2)
    c.arrow((5.75, 5.6), (6.65, 5.6), width=1.5)
    mol(c, 7.05, 5.6, "B", 0.2)
    c.arrow((7.05, 5.2), (6.75, 4.55), color=MADE, width=2.0)
    for k, (x, y) in enumerate(((5.3, 3.9), (6.5, 4.05), (7.7, 3.8), (5.8, 2.85), (7.1, 2.75), (8.3, 2.95))):
        c.circle((x, y), 0.17, fill=tint(GREY, 0.5), color=GREY, width=0.9, layer=MARK)
        a = 1.1 + 1.7 * k
        c.arrow((x + 0.22 * math.cos(a), y + 0.22 * math.sin(a)), (x + 0.62 * math.cos(a), y + 0.62 * math.sin(a)), color=MADE, width=1.4)
    words(c, 6.75, 0.75, ["Bonds change, and the", "neighbours move faster."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    words(c, 11.2, 5.2, r"$T = T_0 + X\,\Delta T_\mathrm{ad}$")
    words(c, 11.2, 4.0, ["how warm = how far"], colour="mutedtext")
    words(c, 11.2, 0.75, ["A step of conversion", "is a step of warmth."])
