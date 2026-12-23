"""E1, Chapter 8, fig:lau-clean-white. Four cloths in daylight and under a violet lamp. The figure keeps its colours in the dark mode."""

from _e1 import page
from _e1_08 import STRUT, stain

from chb.figlib import FILL, FULL, figure

COLOURS = "real"
CLOTHS = (("clean,", "with a brightener", True), ("dirty,", "with a stain", False), ("fat is still in it,", "with a brightener", True), ("clean,", "no brightener", False))


@figure("e1-08-clean-or-white", size=(FULL, 2.75), kind="drawing",
        alt="Four cloths on a line, twice. In daylight the first and the third are white, the second has a brown stain, and the fourth is slightly yellow. In a dark "
            "room under a violet lamp the first and the third glow blue, and the other two stay dark.")
def cloths(c):
    page(c, FULL, 2.75)
    for y, ground, line, name in ((4.0, "#CFE3F1", "#374151", "daylight"), (1.15, "#1B1533", "#A5A0BC", "violet lamp")):
        c.path([(1.7, y), (13.35, y), (13.35, y + 2.7), (1.7, y + 2.7)], closed=True, color=None, fill=ground, layer=FILL)
        c.segment((1.7, y + 2.42), (13.35, y + 2.42), color=line, width=1.0)
        for j, t in enumerate(name.split() if " " in name else [name]):
            c.text((0.8, y + 1.4 - 0.45 * j), STRUT + t)
        for k, (_, _, glow) in enumerate(CLOTHS):
            x = 2.0 + 2.9 * k
            if name == "daylight":
                fill = "#FDFEFF" if glow else ("#ECE3CB" if k == 1 else "#F7F0DC")
            else:
                fill = "#8DB8FF" if glow else ("#262040" if k == 1 else "#322B50")
            c.path([(x, y + 0.3), (x + 0.6, y + 0.22), (x + 1.2, y + 0.33), (x + 1.8, y + 0.22), (x + 2.35, y + 0.3), (x + 2.35, y + 2.42), (x, y + 2.42)], closed=True,
                   color="#6B7280", width=0.8, fill=fill, layer=FILL)
            if k == 1:
                stain(c, (x + 1.2, y + 1.3), 0.45, "#8B5A2B" if name == "daylight" else "#120D24", seed=3, k=0.35 if name == "daylight" else 0.0)
            for d in (0.35, 2.0):
                c.segment((x + d, y + 2.25), (x + d, y + 2.55), color="#B45309", width=2.4)
    for k, (a, b, _) in enumerate(CLOTHS):
        for j, t in enumerate((a, b)):
            c.text((3.17 + 2.9 * k, 0.75 - 0.42 * j), STRUT + t)
