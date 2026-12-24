"""F7, Chapter 1, fig:kal-lab-table. The empty table of the lab with ten angles."""

from _f7 import page

from chb.figlib import WIDE, figure

ANGLES = (120, 100, 90, 80, 72, 60, 50, 45, 40, 30)
HEAD = (("angle", 1.35), ("on each side", 1.95), (r"360$^\circ$ / angle", 2.0), ("I expect", 1.75), ("I see", 1.75), ("closes?", 1.55))


@figure("f7-01-lab-angle-table", size=(WIDE, 2.75), kind="drawing",
        alt="A table to fill in, with ten rows for the angles 120, 100, 90, 80, 72, 60, 50, 45, 40 and 30 degrees. Its columns are the angle, the half of it on each side, 360 degrees divided by the angle, the number of sides that I expect, the number that I see, and whether the figure closes. Only the first column is filled in.")
def table(c):
    page(c, WIDE, 2.75)
    x, top, h = 0.22, 6.75, 0.58
    low = top - h * (len(ANGLES) + 1)
    right = x + sum(w for _, w in HEAD)
    for k in range(len(ANGLES) + 2):
        c.segment((x, top - k * h), (right, top - k * h), color="ink" if k in (0, 1, len(ANGLES) + 1) else "light", width=0.9 if k in (0, 1, len(ANGLES) + 1) else 0.6)
    at = x
    for words, w in HEAD:
        c.text((at + w / 2, top - h / 2), words, size="footnotesize", tick=True)
        c.segment((at, top), (at, low), color="light", width=0.6)
        at += w
    c.segment((right, top), (right, low), color="light", width=0.6)
    for k, a in enumerate(ANGLES):
        c.label((x + HEAD[0][1] / 2, top - (k + 1.5) * h), f"{a}^\\circ", pos="center")
