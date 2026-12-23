"""A1, Chapter 12, fig:elc-drift. One buffer at the start and at the end, and three samples between."""

from _a1_12 import ANALYTE, RIGHT, STRUT, W, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SAMPLES = ((20, 7.12), (35, 7.24), (50, 7.05))
OFF = lambda t: 0.07 * t / 60


@figure("a1-12-drift-in-an-hour", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The pH against the time from 0 to 60 minutes. The buffer reads 6.86 at the start and 6.93 at the end, with a dashed line between. Three samples at 20, 35 and 50 minutes have a dot as read "
            "and a cross a little lower; the gap grows with the time.")
def drift(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 65), (6.80, 7.30), box=(1.6, 1.1, W - 0.6, 5.7))
    f.axes("", "", xticks=range(0, 61, 10), yticks=(6.8, 6.9, 7.0, 7.1, 7.2, 7.3), yticklabels=("6.80", "6.90", "7.00", "7.10", "7.20", "7.30"))
    c.text((W - 0.6, 0.3), STRUT + "minutes", pos="left", gap=0)
    c.text((1.6, 6.15), "pH", pos="right", gap=0)
    c.path([f(0, 6.86), f(60, 6.93)], color=RIGHT, width=1.3, dash="dashed")
    c.path([f(0, 6.86), f(60, 6.86)], color=RIGHT, width=0.9)
    dot(c, *f(0, 6.86), RIGHT, 0.17)
    dot(c, *f(60, 6.93), RIGHT, 0.17)
    c.text(f(0, 6.86), STRUT + "buffer: 6.86", pos="above right", gap=7, color=RIGHT)
    c.text(f(60, 6.93), STRUT + "6.93", pos="below right", gap=5, color=RIGHT)
    for t, p in SAMPLES:
        (x, y), (_, z) = f(t, p), f(t, p - OFF(t))
        c.segment((x, y), (x, z), color=ANALYTE, width=0.9)
        dot(c, x, y, ANALYTE, 0.1)
        for s in (-1, 1):
            c.segment((x - 0.11, z - 0.11 * s), (x + 0.11, z + 0.11 * s), color=ANALYTE, width=1.4)
    c.text(f(20, 7.12), STRUT + "as read", pos="above", gap=4, color=ANALYTE)
    c.text(f(35, 7.24 - OFF(35)), STRUT + "corrected", pos="right", gap=8, color=ANALYTE)
