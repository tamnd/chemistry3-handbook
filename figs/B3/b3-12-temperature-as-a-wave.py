"""B3, Chapter 12, fig:pcr-wave. The temperature of three cycles as a wave. It has no numbers, since the heights differ from text to text."""

from _b3 import EDGE, page
from _b3_01 import words
from _b3_12 import TO_RIGHT
from chb.figlib import FULL, figure

HIGH, LOW, MIDDLE = 4.0, 1.5, 2.75


@figure("b3-12-temperature-as-a-wave", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A line over three equal cycles. In each one it jumps to a high step, named apart, falls to a low step, named find, and rises to a middle step, named copy. The axis of the temperature has no numbers.")
def wave(c):
    page(c, FULL, 2.1)
    c.path([(1.5, 4.7), (1.5, 0.7), (13.2, 0.7)], color=EDGE, width=1.0)
    words(c, 1.4, 5.0, "temperature", "right")
    words(c, 13.2, 0.35, "time", "left")
    for y, w in ((HIGH, "high"), (MIDDLE, "middle"), (LOW, "low")):
        c.segment((1.5, y), (13.2, y), color="#E2E5E9", width=0.7)
        words(c, 1.38, y, w, "left")
    pts = [(1.6, 1.1)]
    for k in range(3):
        x = 1.6 + 3.85 * k
        pts += [(x + 0.35, HIGH), (x + 1.05, HIGH), (x + 1.4, LOW), (x + 2.2, LOW), (x + 2.45, MIDDLE), (x + 3.7, MIDDLE)]
        words(c, x + 0.7, HIGH + 0.32, "apart")
        words(c, x + 1.8, LOW - 0.32, "find")
        words(c, x + 3.05, MIDDLE + 0.32, "copy")
        if k:
            c.segment((x - 0.05, 0.7), (x - 0.05, 4.7), color="#94A3B8", width=0.7, dash="dashed")
        words(c, x + 2.6, 5.0, ("first", "second", "third")[k] + " cycle", colour="mutedtext")
    c.path(pts, color=TO_RIGHT, width=2.0)
