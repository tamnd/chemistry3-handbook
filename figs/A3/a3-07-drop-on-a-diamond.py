"""A3, Chapter 7, fig:ift-diamond. Light turns back inside a crystal, and a thin layer of the drop takes some of it."""

import math

import numpy as np
from _a3_07 import ANALYTE, BEAM, METAL, ONE, frame, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("a3-07-drop-on-a-diamond", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A small crystal in a metal plate with a drop on top. A beam comes from below left, meets the upper face from inside, and leaves below right, a little weaker. Beside it an enlarged view: above the face the light fades within 1 to 2 micrometres.")
def drop_on_a_diamond(c):
    page(c, FULL, 2.8)
    c.polygon([(0.4, 3.6), (7.4, 3.6), (7.4, 4.1), (0.4, 4.1)], fill=tint(METAL, 0.75), color=METAL, width=0.9)
    c.polygon([(2.6, 4.1), (5.2, 4.1), (4.7, 2.6), (3.1, 2.6)], fill="#DBEAFE", color=ONE, width=1.2)
    c.path([(2.9 + 2.0 * s, 4.1 + 0.95 * math.sqrt(max(0, 1 - (2 * s - 1) ** 2))) for s in np.linspace(0, 1, 41)], color=ANALYTE, width=1.4)
    c.arrow((1.6, 1.8), (3.9, 4.1), color=BEAM, width=2.4)
    c.arrow((3.9, 4.1), (6.2, 1.8), color=BEAM, width=1.5)
    say(c, 3.9, 5.5, "a drop", hue=ANALYTE)
    say(c, 6.6, 4.5, "metal plate", small=True)
    say(c, 3.9, 2.2, "diamond", small=True, hue=ONE)
    say(c, 1.5, 1.35, "from the instrument", small=True)
    say(c, 6.1, 1.35, "to the detector,", small=True)
    say(c, 6.1, 0.95, "a little weaker", small=True)
    panel(c, 8.4, 0.5, 13.35, 6.7)
    say(c, 10.85, 6.25, "enlarged", hue="muted")
    c.polygon([(8.6, 0.7), (13.15, 0.7), (13.15, 2.3), (8.6, 2.3)], fill="#DBEAFE", color=None, width=0)
    c.segment((8.6, 2.3), (13.15, 2.3), color=ONE, width=1.4)
    say(c, 9.6, 1.4, "diamond", small=True, hue=ONE)
    say(c, 9.6, 5.6, "drop", small=True, hue=ANALYTE)
    g = frame(c, (0, 5), (0, 1), (8.9, 2.3, 12.2, 5.4))
    for k in range(16):
        h = 5 * k / 16
        w = 2.4 * math.exp(-h / 2.0)
        c.segment((10.85 - w / 2, g(0, h / 5)[1] + 0.08), (10.85 + w / 2, g(0, h / 5)[1] + 0.08), color=BEAM, width=1.6)
    y = g(0, 0.4)[1]
    c.arrow((12.45, 2.3), (12.45, y), color="ink", width=1.0)
    say(c, 12.45, y + 0.3, r"2 {\textmu}m", small=True)
