"""F3, Chapter 5, fig:bud-before-and-after. The budget of one density, and that of the ratio of two."""

from math import sqrt

from _f3_05 import BUDGET, MEAN, RATIO_LINE, READ, SPREAD, TOTAL, bar

from chb.figlib import FULL, figure

BOTH = {"marks": 0, "scale": 0, "hand": sqrt(2) * BUDGET["hand"], "steps": sqrt(2) * BUDGET["steps"]}
assert f"{BOTH['hand']:.2f} {BOTH['steps']:.2f}" == "0.61 0.11"


@figure("f3-05-before-and-after", size=(FULL * 0.9, 1.9), panels=2, cols=2, kind="graph",
        alt="Two panels with bars in percent. One density: marks 2.31, scale 1.15, hand 0.43, steps 0.08, together 2.62. The ratio: "
            "marks 0, scale 0, hand 0.61, steps 0.11, together 0.62.")
def before_and_after(cs):
    for c, lines, whole, words in zip(cs, (BUDGET, BOTH), (TOTAL, RATIO_LINE), ("one density", "salt water against water"), strict=True):
        rule = max(lines, key=lines.get)
        for i, k in enumerate(("marks", "scale", "hand", "steps", "together")):
            u = whole if k == "together" else lines[k]
            y, unit = -1.0 * i - (0.3 if i == 4 else 0), 2.5
            colour = SPREAD if i == 4 else MEAN if k == rule else READ
            if u:
                bar(c, 0, y, u * unit, 0.6, colour, i == 4)
            c.text((-0.2, y), k, pos="left", gap=0)
            c.text((u * unit + 0.2, y), f"{u:.2f}" + r"\%" if u else "0", pos="right", gap=0, color=colour)
        c.segment((0, 0.5), (0, -4.7), width=0.7)
        c.segment((-2.7, -3.65), (8.4, -3.65), color="muted", width=0.6)
        c.caption = words
