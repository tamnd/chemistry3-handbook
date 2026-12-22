"""F3, Chapter 4, fig:tru-blank-bar. The sample and its blank: the same work twice, and only the sample is missing."""

from _f3_04 import MEAN, READ, tint

from chb.figlib import FULL, figure

SAMPLE, BLANK = 20.87, 0.15
assert round(SAMPLE - BLANK, 2) == 20.72


@figure("f3-04-blank-bar", size=(FULL, 1.9), kind="drawing",
        alt="Two rows of boxes. The upper row, the analysis, has the boxes vinegar, water, indicator, the same flask and the "
            "same eye, and it needs 20.87 millilitres. The lower row, the blank, has a dashed empty box in the place of "
            "the vinegar and then the same boxes, and it needs 0.15 millilitres. The difference, 20.72 millilitres, "
            "belongs to the vinegar.")
def blank_bar(c):
    names = [("vinegar", 1.5), ("water", 1.2), ("indicator", 1.5), ("same flask", 1.7), ("same eye", 1.5)]
    for y, head, ml, full in ((1.75, "analysis", SAMPLE, True), (0.85, "blank", BLANK, False)):
        c.text((0, y + 0.3), head, pos="right", gap=0)
        x = 1.35
        for k, (n, w) in enumerate(names):
            box = [(x, y), (x + w, y), (x + w, y + 0.6), (x, y + 0.6)]
            if k == 0 and not full:
                c.polygon(box, color=READ, width=0.9, dash="dashed")
                c.text((x + w / 2, y + 0.3), "nothing", pos="center", color="muted")
            else:
                c.polygon(box, fill=tint(READ, 0.55) if k == 0 else tint("muted", 0.8), color=READ if k == 0 else "muted",
                          width=0.8)
                c.text((x + w / 2, y + 0.3), n, pos="center")
            x += w + 0.08
        c.text((10.4, y + 0.3), f"{ml:.2f} mL", pos="left", gap=0, color=MEAN if not full else "ink")
    c.segment((8.9, 0.66), (10.4, 0.66), width=0.7)
    c.text((10.4, 0.3), f"{SAMPLE - BLANK:.2f} mL", pos="left", gap=0, color=READ)
    c.text((8.85, 0.3), "the vinegar itself", pos="left", gap=0, color=READ)
