"""B1, Chapter 12, fig:dna-three-views. DNA as white threads in a glass, as a screw of two chains from 1BNA, and as a pair of bases."""

import numpy as np
from _b1 import DNA, page, scalebar, tint
from _b1_12 import GREY, SECOND, base, dots, frame, helix, look, protons, say
from chb.figlib import FULL, figure

H, S = 2.9, 0.135
COLOURS = "real"


@figure("b1-12-three-views-dna", size=(FULL, H), kind="three-views",
        alt="Three panels. Left, for the eye: a narrow glass with a clear layer over a red one, and white threads that rise from the border. Middle, the molecule: two bands, dark and light blue, wind around each other, with bars between them, and a ruler of 2 nanometres. Right, the formula: the flat bases adenine and thymine side by side, with two dotted hydrogen bonds between them.")
def f(c):
    page(c, FULL, H)
    for x, name in ((1.75, "the eye"), (5.35, "the molecule"), (10.35, "the formula")):
        say(c, x, 6.95, name)
    for x in (3.5, 7.2):
        c.segment((x, 0.35), (x, 6.7), color="light", width=0.8)
    x0, x1, y0, y1 = 0.9, 2.6, 1.1, 6.0
    c.polygon([(x0, y0), (x1, y0), (x1, 3.0), (x0, 3.0)], color=None, fill="#F3B5B0")
    c.polygon([(x0, 3.0), (x1, 3.0), (x1, 5.2), (x0, 5.2)], color=None, fill="#EEF4F8")
    c.segment((x0, 5.2), (x1, 5.2), color="#9DB4C4", width=0.8)
    rng = np.random.default_rng(3)
    for k in range(17):
        x = x0 + 0.2 + 1.2 * k / 16 + 0.05
        t = np.linspace(0, 1, 18)
        way = np.cumsum(rng.normal(0, 0.025, 18))
        c.path(np.stack([x + way + 0.12 * np.sin(5 * t + k), 2.9 + rng.uniform(0.7, 1.7) * t], axis=1), color="#B4BCC6", width=1.7)
        c.path(np.stack([x + way + 0.12 * np.sin(5 * t + k), 2.9 + rng.uniform(0.7, 1.7) * t], axis=1), color="white", width=1.1)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=1.3)
    say(c, 1.75, 0.6, "white threads", GREY)
    helix(c, look((5.35, 3.95), S, -40), 3.2, 1.8)
    scalebar(c, 5.35 - 5 * S * 2, 0.85, 20 * S, "2 nm", above=False)
    left, right = frame((10.35, 3.6), 0.44), frame((10.35, 3.6), 0.44, True)
    a = base(c, "A", left, fill=tint(DNA, 0.82), hydrogens=True, room=0.15)
    t = base(c, "T", right, fill=tint(SECOND, 0.75), hydrogens=True, room=0.15)
    dots(c, protons("A", "N6", a)[0], t["O4"])
    dots(c, protons("T", "N3", t)[0], a["N1"])
    say(c, 8.9, 0.9, "adenine", DNA)
    say(c, 11.7, 0.9, "thymine", DNA)
