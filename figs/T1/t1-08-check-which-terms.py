"""T1, Chapter 8, Section 1. The check question with four boxes: pump, radiator, valve, heater with a cable. No answer in it."""

from _t1 import MASS, arrow, dotted_box, page, tint, words
from _t1_08 import METAL, motor, pump, rect, valve

from chb.figlib import FULL, figure

H = 1.95


@figure("t1-08-check-which-terms", size=(FULL, H), kind="apparatus",
        alt="Four boxes with a dotted line round each and a stream through each: a pump that a motor turns through a shaft, a radiator in a room, a valve, and a heater in a pipe with a cable. Heat and work are not drawn.")
def way(c):
    page(c, FULL, H)
    y = 2.55
    for k, name in enumerate(("pump", "radiator", "valve", "heater with a cable")):
        x = 1.72 + 3.34 * k
        words(c, x, 0.45, name)
        words(c, x, 4.55, "ABCD"[k])
        dotted_box(c, x - 0.95, 1.2, x + 0.95, 3.35)
        if k == 1:
            for i in range(5):
                rect(c, x - 0.7 + 0.29 * i, 1.7, x - 0.46 + 0.29 * i, 2.95, fill=tint(METAL, 0.5))
            c.segment((x - 0.7, 1.85), (x + 0.7, 1.85), width=0.8)
            c.segment((x - 0.7, 2.8), (x + 0.7, 2.8), width=0.8)
            arrow(c, [(x - 1.5, 2.8), (x - 0.72, 2.8)], "mass")
            arrow(c, [(x + 0.7, 1.85), (x + 1.55, 1.85)], "mass")
            continue
        arrow(c, [(x - 1.5, y if k else 1.9), (x + 1.55, y if k else 1.9)], "mass")
        if k == 0:
            pump(c, x, 1.9, 0.4, MASS)
            c.segment((x, 2.3), (x, 3.55), width=1.8)
            motor(c, x, 3.85, 0.32)
        if k == 2:
            valve(c, x, y, 0.38)
        if k == 3:
            rect(c, x - 0.65, y - 0.35, x + 0.65, y + 0.35, colour="ink", width=1.0, fill="white")
            zig = [(x - 0.5 + 0.1 * i, y + (0.16 if i % 2 else -0.16)) for i in range(11)]
            c.path(zig, width=1.3)
            c.path([(x + 0.5, y - 0.16), (x + 0.5, y + 0.9), (x + 0.5, 3.85)], width=1.4)
            rect(c, x + 0.36, 3.85, x + 0.64, 4.08, fill=tint(METAL, 0.3))
            for d in (-0.07, 0.07):
                c.segment((x + 0.5 + d, 4.08), (x + 0.5 + d, 4.25), width=1.2)
