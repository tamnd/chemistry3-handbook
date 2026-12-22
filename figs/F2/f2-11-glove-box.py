"""F2, Chapter 11, fig:air-glove-box. A glove box from the front, with its lock, its filter and its meters. An idea, no real model."""

from _f2_03 import GLOVE, spline
from _f2_11 import GLASS, GOOD, STEEL, tint
from _f2_11_line import FILL, bulb, pipe
from _f2_label import number

from chb.figlib import FULL, figure


@figure("f2-11-glove-box", size=(FULL, 2.6), kind="drawing",
        alt="A box on legs with a large window (1). Two long gloves (2) hang from round openings in the window into the box, one of them holds a small flask. On the right side is a tube with two doors, the lock (3). "
            "On the left a pipe goes from the box through a filter (4) and back. On the top stand three meters for oxygen, water and pressure (5).")
def box(c):
    c.view(0, 13.4, 0, 6.57)
    x0, x1, y0, y1 = 3.2, 9.6, 1.1, 5.2
    for x in (3.7, 9.1):
        c.segment((x, 0.1), (x, y0), color=STEEL, width=4.0)
    pipe(c, [(x0, 4.6), (1.2, 4.6), (1.2, 1.7), (x0, 1.7)], fill=FILL["gas"], w=8.0)
    c.rounded_rect(0.65, 2.35, 1.75, 4.0, 0.1, fill=tint(GOOD, 0.55), color="ink", width=1.0)
    for k in range(5):
        c.segment((0.8, 2.6 + 0.29 * k), (1.6, 2.6 + 0.29 * k), color=GOOD, width=0.9)
    c.segment((2.0, 4.6), (2.75, 4.6), color="ink", width=1.0, arrow="<-")
    c.segment((2.0, 1.7), (2.75, 1.7), color="ink", width=1.0, arrow="->")
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(STEEL, 0.6), color="ink", width=1.2)
    c.polygon([(x0 + 0.35, y0 + 0.35), (x1 - 0.35, y0 + 0.35), (x1 - 0.75, y1 - 0.35), (x0 + 0.75, y1 - 0.35)], fill=FILL["gas"], color=GLASS, width=1.6)
    # shelf with bottles, behind
    c.segment((4.35, 4.0), (8.45, 4.0), color=STEEL, width=1.4)
    for k, (x, h) in enumerate(((4.7, 0.42), (5.2, 0.55), (5.65, 0.35), (7.6, 0.5), (8.1, 0.4))):
        c.rounded_rect(x - 0.15, 4.03, x + 0.15, 4.03 + h, 0.05, fill=("#FFFFFF", tint(GOOD, 0.4), "#8A5A2B", "#FFFFFF", "#8A5A2B")[k], color="ink", width=0.7)
    # gloves from round openings
    bulb(c, (6.62, 2.75), 0.36, "gas")
    for x, s in ((5.0, 1), (7.8, -1)):
        c.circle((x, 2.05), 0.55, fill=tint(GLOVE, 0.15), color="ink", width=1.2)
        arm = spline([(x - 0.4 * s, 2.3), (x + 0.0, 2.95), (x + 0.85 * s, 3.18), (x + 1.3 * s, 3.05), (x + 1.25 * s, 2.72), (x + 0.7 * s, 2.62), (x + 0.42 * s, 1.85)], 8)
        c.polygon(arm, fill=tint(GLOVE, 0.35), color=GLOVE, width=1.0)
        for k in range(3):
            c.path([(x + (0.05 + 0.24 * k) * s, 2.42 + 0.08 * k), (x + (0.1 + 0.26 * k) * s, 2.75 + 0.09 * k)], color=GLOVE, width=0.7)
        for k in range(3):
            y = 2.98 - 0.14 * k
            c.segment((x + 1.02 * s, y), (x + 1.36 * s, y - 0.02), color=GLOVE, width=3.0)
    # lock
    c.polygon([(x1, 2.0), (12.1, 2.0), (12.1, 3.5), (x1, 3.5)], fill=tint(STEEL, 0.75), color="ink", width=1.2)
    for x in (x1 + 0.05, 12.15):
        c.rounded_rect(x - 0.13, 1.8, x + 0.13, 3.7, 0.06, fill=tint(STEEL, 0.1), color="ink", width=1.0)
    c.segment((12.28, 2.75), (12.6, 2.75), color="ink", width=2.0)
    # meters
    for k, words in enumerate((r"O$_2$", r"H$_2$O", "Pa")):
        x = 5.2 + 1.35 * k
        c.rounded_rect(x - 0.55, 5.28, x + 0.55, 5.95, 0.08, fill="white", color="ink", width=1.0)
        c.text((x, 5.61), r"\strut " + words, gap=0)
    for n, p in ((1, (4.45, 3.55)), (2, (4.25, 1.75)), (3, (10.85, 2.75)), (4, (0.3, 3.2)), (5, (3.95, 5.6))):
        number(c, p, n)
