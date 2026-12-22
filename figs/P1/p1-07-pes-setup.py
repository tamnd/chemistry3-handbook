"""P1, Chapter 7, fig:per-pes-setup. The parts of a photoelectron spectrometer, cut open. Not to scale."""

import math

from _p1_07 import ACC, WARM, tint

from chb.figlib import FULL, figure


@figure("p1-07-pes-setup", size=(FULL, 2.35), kind="apparatus",
        alt="A photoelectron spectrometer in section. A lamp at the left sends light into a box with a gas at low "
            "pressure. An electron leaves an atom upwards, enters the gap between two curved plates, and only an electron "
            "with the right speed reaches the counter at the other end. A pump keeps the inside empty.")
def pes_setup(c):
    # the lamp and the light
    c.rounded_rect(0, 1.0, 2.1, 2.4, 0.2, fill=tint(WARM, 0.8), width=1.0)
    c.text((1.05, 1.7), "lamp", pos="center")
    xs = [2.15 + 0.03 * k for k in range(0, 91)]
    c.path([(x, 1.7 + 0.16 * math.sin(2 * math.pi * (x - 2.15) / 0.45)) for x in xs], color=WARM, width=1.2)
    c.arrow((4.85, 1.7), (5.25, 1.7), color=WARM, width=1.2)
    c.text((3.15, 1.35), "light of", pos="below")
    c.text((3.15, 0.85), "one energy", pos="below")
    # the gas box
    c.path([(4.4, 1.35), (4.4, 0.2), (7.2, 0.2), (7.2, 3.0), (6.15, 3.0)], width=1.4)
    c.path([(4.4, 2.0), (4.4, 3.0), (5.45, 3.0)], width=1.4)
    for x, y in ((4.9, 0.6), (5.7, 0.75), (6.6, 0.5), (6.75, 1.5), (6.5, 2.5), (4.85, 2.6)):
        c.circle((x, y), 0.13, fill=tint("ink", 0.7), color="muted", width=0.6)
    c.circle((5.55, 1.7), 0.17, fill=tint(ACC, 0.4), color=ACC, width=0.9)
    c.text((7.35, 0.75), "gas at low pressure", pos="right")
    # the curved plates: a half circle round (8.8, 4.0)
    o, a, b = (8.8, 4.0), 2.45, 3.55
    for r in (a, b):
        c.arc(o, r, 0, 180, width=2.0)
    c.arrow((5.62, 1.9), (5.8, 3.95), color=ACC, width=1.4)
    c.arc(o, 3.0, 0, 180, color=ACC, width=1.4)
    c.arrow((11.8, 4.05), (11.8, 3.55), color=ACC, width=1.4)
    c.arc(o, 3.0, 105, 180, color=ACC, width=0.5)
    c.path([(5.92, 4.5), (6.0, 4.95), (6.2, 5.2), (6.5, 5.05)], color="muted", width=1.0, dash="dashed")
    c.text((4.6, 5.9), "a slow one hits", pos="left")
    c.text((4.6, 5.4), "the inner plate", pos="left")
    c.segment((4.65, 5.55), (6.0, 5.1), width=0.5, color="muted")
    c.text((8.8, 4.75), "two charged plates:", pos="center")
    c.text((8.8, 4.2), "one speed gets through", pos="center")
    c.rounded_rect(11.0, 2.7, 12.6, 3.5, 0.15, fill=tint(ACC, 0.8), width=1.0)
    c.text((11.8, 3.1), "counter", pos="center")
    c.text((5.55, 3.5), "electron", pos="left", color=ACC)
    c.view(-0.2, 13.0, 0.0, 7.7)
