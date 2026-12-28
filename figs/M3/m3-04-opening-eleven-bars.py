"""M3, Chapter 4, opening. Eleven bars after the test, stretched as the class measured it."""

# names
import math

from _m3 import GREY, line, page, says, words
from _m3_04 import NAMES, TINTS, bars, cards, flat_bar, kind

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("m3-04-opening-eleven-bars", size=(FULL, H), kind="drawing",
        alt="Eleven flat bars stand side by side, each torn in two at a narrow place. A dashed line shows how high all of them were before the test. Two bars of steel 1018 stand 13 and 14 percent above it, two of steel 4130 34 and 32 percent, three of brass 40, 38 and 27 percent, two of copper 21 and 22 percent, two of aluminium 18 and 15 percent. Below the bars are two rows of empty boxes, for the strongest and the stiffest bar.")
def eleven(c):
    page(c, FULL, H)
    y0, tall = 2.35, 3.6
    c.segment((1.85, y0 + tall), (13.35, y0 + tall), color="mutedtext", width=1.0, dash="dashed")
    words(c, 1.75, y0 + tall, ["before", "the test"], pos="left", colour="mutedtext", line=0.36, gap=0)
    last, xs = None, []
    x = 1.85
    for name in bars():
        x += 0.95 if kind(name) == last else 1.2
        last = kind(name)
        xs.append((name, x))
    shift = (1.95 + 13.3) / 2 - (xs[0][1] + xs[-1][1]) / 2
    groups = {}
    for name, x in xs:
        x += shift
        long, _, area = cards()[name]
        h = y0 + tall * (0.62 if name in ("brass-3", "steel-1018-1", "copper-2") else 0.45 if name in ("aluminium-1", "steel-4130-2") else 0.54)
        flat_bar(c, x, y0, y0 + tall * (1 + long), 0.62, colour=TINTS[kind(name)], neck=(h, 0.62 * math.sqrt(area)), gap=0.09, share=0.6)
        words(c, x, y0 + tall * (1 + long) + 0.24, rf"{100 * long:.0f}\,\%", colour="mutedtext")
        groups.setdefault(kind(name), []).append(x)
        for y in (1.42, 0.86):
            c.rounded_rect(x - 0.3, y - 0.2, x + 0.3, y + 0.2, 0.06, color=GREY, width=0.8)
    for k, g in groups.items():
        words(c, sum(g) / len(g), 2.02, NAMES[k])
    words(c, 1.75, 1.42, "strongest?", pos="left", gap=0)
    words(c, 1.75, 0.86, "stiffest?", pos="left", gap=0)
    says(c, 13.35, 0.28, "measured, with two marks 50 mm apart on each bar; the place of the neck is drawn freely")
