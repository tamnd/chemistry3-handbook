"""A1, Chapter 12, fig:elc-buffer-temperature. The certified pH of a buffer of two phosphates."""

from _a1_12 import RIGHT, STRUT, W, dot, page, phosphate

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = phosphate()


@figure("a1-12-buffer-with-temperature", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Eleven dots with bars from 5 to 50 degrees. The pH falls from 6.951 at 5 degrees to 6.864 at 25 degrees and 6.833 at 50 degrees, and the curve gets flat.")
def buffer(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 55), (6.80, 6.98), box=(1.7, 1.1, W - 0.6, 5.7))
    f.axes("", "", xticks=range(0, 56, 5), yticks=(6.80, 6.84, 6.88, 6.92, 6.96), yticklabels=("6.80", "6.84", "6.88", "6.92", "6.96"))
    c.text((W - 0.6, 0.3), STRUT + "temperature in °C", pos="left", gap=0)
    c.text((1.7, 6.15), "pH", pos="right", gap=0)
    c.path(f.pts(*zip(*ROWS, strict=True)), color=RIGHT, width=1.2)
    for t, p in ROWS:
        x, y = f(t, p)
        h = f.ky * 0.010
        c.segment((x, y - h), (x, y + h), color="ink", width=0.9)
        for s in (-h, h):
            c.segment((x - 0.09, y + s), (x + 0.09, y + s), color="ink", width=0.9)
        dot(c, x, y, RIGHT, 0.1)
    for t, w in ((5, "in the refrigerator: 6.951"), (25, "in the room: 6.864"), (50, "6.833")):
        p = dict(ROWS)[t]
        c.text(f(t, p) + ((0.2, 0.15) if t < 50 else (0, 0.55)), STRUT + w, pos="right" if t < 50 else "above", gap=2)
