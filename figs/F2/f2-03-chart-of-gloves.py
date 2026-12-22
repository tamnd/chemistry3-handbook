"""F2, Chapter 3, fig:eha-chart-of-gloves. Breakthrough times from the chart of one maker for a thin nitrile glove, on a scale of powers of ten."""

import math

from _f2_03 import GLOVE, LIQUID

from chb.figlib import FULL, figure, tint

# Kimberly-Clark, Nitrile Gloves Chemical Resistance Guide, 1/15: minutes; 480 means more than 480, 0.7 stands for "less than 1"
TIMES = [("methanol", 0.7), ("acetone", 1), ("dichloromethane", 1), (r"sulfuric acid, 95 to 98 \%", 1), (r"acetic acid, 99.7 \%", 5), ("ethanol", 7), ("hexane", 16),
         ("isopropyl alcohol", 29), (r"sulfuric acid, 47 \%", 480), (r"sodium hydroxide, 50 \%", 480)]


@figure("f2-03-chart-of-gloves", size=(FULL, 3.1), kind="graph", aspect="auto",
        alt="Ten bars on a scale of minutes that goes 1, 10, 100. Methanol less than 1 minute. Acetone, dichloromethane and sulfuric acid of 95 to 98 percent 1 minute. "
            "Acetic acid of 99.7 percent 5 minutes, ethanol 7, hexane 16, isopropyl alcohol 29. Sulfuric acid of 47 percent and sodium hydroxide of 50 percent more "
            "than 480 minutes, with an open end.")
def chart(c):
    lo = math.log10(0.5)
    for t, words in ((1, "1"), (10, "10"), (100, "100"), (480, "480")):
        c.segment((math.log10(t), -0.5), (math.log10(t), 9.6), color="light" if t != 480 else "muted", width=0.7, dash="solid" if t != 480 else "dashed")
        c.text((math.log10(t), -0.5), words, pos="below", gap=3)
    c.segment((lo, -0.5), (3.12, -0.5), width=0.8)
    c.text((math.log10(22), -1.25), "breakthrough time in minutes", pos="below", gap=3)
    for i, (words, t) in enumerate(TIMES):
        y = 9 - i
        x = math.log10(t)
        open_end = t == 480
        colour = GLOVE if open_end else LIQUID
        c.polygon([(lo, y - 0.3), (x, y - 0.3), (x, y + 0.3), (lo, y + 0.3)], fill=tint(colour, 0.5), color=None)
        c.path([(x, y + 0.3), (lo, y + 0.3), (lo, y - 0.3), (x, y - 0.3)] if open_end else [(x, y + 0.3), (lo, y + 0.3), (lo, y - 0.3), (x, y - 0.3), (x, y + 0.3)], color=colour, width=0.8)
        if open_end:
            c.path([(x + 0.02, y), (x + 0.2, y)], color=colour, width=1.2, arrow="->")
        c.text((lo, y), words, pos="left", gap=4)
        c.text((x + (0.2 if open_end else 0), y), "less than 1" if t < 1 else "over 480" if open_end else f"{t}", pos="right", gap=4)
