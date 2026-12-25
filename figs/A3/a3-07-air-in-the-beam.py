"""A3, Chapter 7, fig:ift-air. The empty beam: the lamp, and what water vapour and carbon dioxide take from it."""

import numpy as np
from _a3_07 import ONE, curve, foothold, frame, model, page, say, under
from chb.figlib import FULL, figure


@figure("a3-07-air-in-the-beam", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="A wide hill, the light of the lamp, with four gaps. Carbon dioxide takes light at 667 and 2349 per centimetre, water vapour near 1595 and in a double gap near 3657 and 3756.")
def air_in_the_beam(c):
    page(c, FULL, 2.8)
    model(c, 13.3, 6.8, "model of the lamp and of the widths")
    g = frame(c, (400, 4000), (0, 1.08), (0.6, 1.4, 13.0, 5.4))
    hump = lambda v: (v / 2000) ** 3 / (np.exp(1.4388 * v / 1000) - 1) * 13.2 / (1 + np.exp(-(v - 520) / 60))
    gaps = [(667.38, 22, 0.75), (2349.16, 38, 0.9), (1594.59, 110, 0.55), (3656.65, 45, 0.3), (3755.79, 60, 0.6)]
    left = lambda v: hump(v) * np.prod([1 - d * np.exp(-(((v - at) / w) ** 2)) for at, w, d in gaps], axis=0)
    curve(c, g, hump, "muted", 1.0, n=500, dash="dashed")
    under(c, g, left, "#B45309", 0.86, n=900, width=1.4)
    for at, words, hue, y in ((667.38, "carbon dioxide", "ink", 3.95), (2349.16, "carbon dioxide", "ink", 6.0), (1594.59, "water", ONE, 6.0), (3706, "water", ONE, 3.95)):
        x = g(at, 0)[0]
        say(c, x + (0.35 if at < 700 else 0), y, words, hue=hue, small=True)
        c.arrow((x, y - 0.25), (x, max(g(at, float(left(np.array([at]))[0]))[1], 1.5) + 0.12), color=hue, width=0.8)
    foothold(c, g, (4000, 3000, 2000, 1000, 400), drop=0.32)
    say(c, 6.8, 0.4, "waves in one centimetre; in most spectra this axis runs the other way", small=True, hue="muted")
