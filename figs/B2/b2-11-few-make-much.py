"""B2, Chapter 11, fig:mtc-few-make-much. A small mitochondrion and its charges."""

import math

from _b2_11 import ELECTRON, GREY, PROTON, page, proton, say, tint
from chb.figlib import FULL, figure

H = 2.95


@figure("b2-11-few-make-much", size=(FULL, H), kind="drawing",
        alt="A round sac. Along the outer face of its wall stands a dense row of plus signs, and along the inner face a dense row of minus signs. In "
            "the water inside are only five hydrogen ions. Words at the right: 50,000 charges make 160 millivolts, and 5 H+ are free inside at pH "
            "7.8.")
def draw(c):
    page(c, FULL, H)
    x, y = 4.0, 4.05
    c.circle((x, y), 2.75, n=90, fill=tint(GREY, 0.72), color=GREY, width=1.2)
    c.circle((x, y), 2.35, n=90, fill="white", color=GREY, width=1.2)
    for k in range(48):
        a = 2 * math.pi * k / 48
        proton(c, x + 2.95 * math.cos(a), y + 2.95 * math.sin(a), 0.12)
    for k in range(44):
        a = 2 * math.pi * k / 44
        u, v = x + 2.17 * math.cos(a), y + 2.17 * math.sin(a)
        c.segment((u - 0.08, v), (u + 0.08, v), color=ELECTRON, width=1.5)
    for u, v in ((-0.9, 0.7), (0.55, 1.05), (1.05, -0.35), (-0.2, -0.2), (-0.75, -1.15)):
        proton(c, x + u, y + v, 0.17)
    say(c, x, 0.35, "0.5 µm³ of water, 5 µm² of wall", color="mutedtext")
    c.segment((6.75, 4.9), (7.75, 5.45), width=0.8)
    say(c, 7.9, 5.75, r"\textbf{50\,000} charges on the wall", "right", PROTON)
    say(c, 7.9, 5.25, "they make 160 mV", "right")
    c.segment((5.25, 3.2), (7.75, 3.2), width=0.8)
    say(c, 7.9, 3.4, r"\textbf{5} free $\mathrm{H^+}$ inside", "right", PROTON)
    say(c, 7.9, 2.9, "at pH 7.8, at this moment", "right")
    say(c, 7.9, 1.5, "all others sit on buffers", "right", "mutedtext")
    say(c, 7.9, 1.05, "and are not drawn", "right", "mutedtext")
