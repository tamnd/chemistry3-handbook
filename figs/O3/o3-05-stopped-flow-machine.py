"""O3, Chapter 5, fig:hid-stopped-flow-machine. Two syringes, a mixer, a cell with a beam of light, and a stop."""

from _o3 import GREY, HEAVY, OUT, STRUT, tint
from _o3_05 import A_INK, B_INK, page

from chb.figlib import FULL, figure


@figure("o3-05-stopped-flow-machine", size=(FULL, 2.3), kind="apparatus",
        alt="A sketch from left to right: a plate pushes two syringes, two thin pipes lead to a mixer, a channel leads through a cell with a beam of light across it, and a stop syringe ends the flow.")
def views(c):
    page(c, FULL, 2.3)
    c.rounded_rect(0.3, 1.35, 0.6, 4.65, 0.03, color="ink", width=1.0, fill=tint(GREY, 0.6))
    c.arrow((0.05, 0.95), (1.5, 0.95), color="ink", width=1.4)
    c.text((1.6, 0.95), STRUT + "push", pos="right", gap=0)
    for y, ink, t in ((3.95, A_INK, "A"), (2.05, B_INK, "B")):
        c.rounded_rect(1.5, y - 0.4, 3.9, y + 0.4, 0.04, color="ink", width=1.0, fill="white")
        c.rounded_rect(2.2, y - 0.38, 3.88, y + 0.38, 0.02, color=None, fill=tint(ink, 0.8))
        c.segment((2.2, y - 0.4), (2.2, y + 0.4), color="ink", width=2.0)
        c.segment((0.6, y), (2.2, y), color="ink", width=1.6)
        c.text((3.05, y), STRUT + t)
        for w, col in ((4.6, "ink"), (3.0, tint(ink, 0.8))):
            c.path([(3.9, y), (4.6, y), (5.35, 3.0)], color=col, width=w)
    c.text((2.7, 4.7), STRUT + "two syringes", pos="center")
    for w, col in ((6.0, "ink"), (4.4, tint(HEAVY, 0.8))):
        c.segment((5.6, 3.0), (10.6, 3.0), color=col, width=w)
    c.circle((5.55, 3.0), 0.36, fill=tint(HEAVY, 0.8), color="ink", width=1.0)
    c.text((5.55, 3.85), STRUT + "mixer")
    # the cell with the beam from above to the eye of the machine below
    c.rounded_rect(7.75, 2.6, 8.75, 3.4, 0.04, color="ink", width=1.1, fill=tint(HEAVY, 0.8))
    c.circle((8.25, 4.75), 0.2, fill=tint(OUT, 0.5), color=OUT, width=1.0)
    c.arrow((8.25, 4.5), (8.25, 1.65), color=OUT, width=1.6)
    c.rounded_rect(7.85, 1.2, 8.65, 1.6, 0.04, color="ink", width=1.0, fill=tint(GREY, 0.7))
    c.text((8.55, 4.75), STRUT + "lamp", pos="right", gap=0)
    c.text((8.85, 1.4), STRUT + "light meter", pos="right", gap=0)
    c.text((7.6, 2.3), STRUT + "cell", pos="left", gap=0)
    # the stop
    c.rounded_rect(10.6, 2.6, 12.4, 3.4, 0.04, color="ink", width=1.0, fill="white")
    c.rounded_rect(10.62, 2.62, 11.7, 3.38, 0.02, color=None, fill=tint(HEAVY, 0.8))
    c.segment((11.7, 2.6), (11.7, 3.4), color="ink", width=2.0)
    c.segment((11.7, 3.0), (12.85, 3.0), color="ink", width=1.6)
    c.rounded_rect(12.85, 2.3, 13.15, 3.7, 0.03, color="ink", width=1.0, fill=tint(GREY, 0.6))
    c.text((11.9, 3.75), STRUT + "stop")
    c.arrow((5.95, 0.55), (8.2, 0.55), color=GREY, width=0.9, both=True)
    c.text((8.4, 0.55), STRUT + "blind time: from the mixer to the light", pos="right", gap=0, color="mutedtext", size="footnotesize")
    c.segment((5.95, 0.4), (5.95, 2.55), color=GREY, width=0.6, dash="dotted")
