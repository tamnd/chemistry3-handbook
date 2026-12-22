"""F3, Chapter 5, fig:bud-drag-a-line. The budget without the hand and without the marks. Moving: drag-a-line."""

from _f3_05 import BUDGET, MEAN, READ, SPREAD, TOTAL, total

from chb.figlib import FULL, figure, tint


@figure("f3-05-drag-a-line", size=(FULL * 0.95, 1.8), panels=2, cols=2, kind="graph",
        alt="Two panels with bars for the marks, the scale, the hand and the total. In the first the bar of the hand is empty, and the total "
            "is 2.58 instead of 2.62 percent. In the second the bar of the marks is empty, and the total is 1.23.")
def drag_a_line(cs):
    for c, gone, words in zip(cs, ("hand", "marks"), ("the hand is perfect", "the marks are perfect"), strict=True):
        new = total({**BUDGET, gone: 0}.values())
        for i, k in enumerate(("marks", "scale", "hand", "together")):
            u = TOTAL if k == "together" else BUDGET[k]
            now = new if k == "together" else 0 if k == gone else u
            colour = SPREAD if k == "together" else MEAN if k == "marks" else READ
            y, unit = -1.0 * i - (0.3 if i == 3 else 0), 2.6
            c.polygon([(0, y - 0.3), (u * unit, y - 0.3), (u * unit, y + 0.3), (0, y + 0.3)], color="muted", width=0.7, dash="dotted")
            if now:
                c.polygon([(0, y - 0.3), (now * unit, y - 0.3), (now * unit, y + 0.3), (0, y + 0.3)], color=colour, width=0.8,
                          fill=SPREAD if i == 3 else tint(colour, 0.65))
            c.text((-0.2, y), k, pos="left", gap=0)
            c.text((max(u, now) * unit + 0.2, y), f"{now:.2f}" + r"\%" if now else "0", pos="right", gap=0, color=colour)
        c.segment((-2.6, -2.63), (8.6, -2.63), color="muted", width=0.6)
        c.caption = words
