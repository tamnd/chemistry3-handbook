"""A3, Chapter 7, fig:ift-all-at-once. The same time and the same detector noise: 256 places one after the other, and all in a sum."""

import numpy as np
from _a3_07 import ANALYTE, frame, line, model, page, panel, say
from chb.figlib import FULL, figure


@figure("a3-07-all-at-once-wins", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two spectra of the same three lines after the same time. Left, with a slit, the lines are nearly lost in noise. Right, with a moving mirror, the same three lines stand out, and the noise is about six times smaller.")
def all_at_once_wins(c):
    page(c, FULL, 3.0)
    m, rng = 256, np.random.default_rng(12)
    k = np.arange(m)
    true = 1.0 * np.exp(-(((k - 70) / 4) ** 2)) + 0.45 * np.exp(-(((k - 130) / 4) ** 2)) + 0.7 * np.exp(-(((k - 200) / 4) ** 2))
    noise = 0.3
    slit = true + rng.normal(0, noise, m)
    waves = np.cos(np.pi * np.outer(k + 0.5, k + 0.5) / m)
    glass = true + 4 / m * waves @ rng.normal(0, noise, m)
    model(c, 13.3, 7.3)
    for x0, title, y in ((0.1, "one place after the other", slit), (6.85, "all places at once", glass)):
        panel(c, x0, 0.1, x0 + 6.5, 6.95)
        say(c, x0 + 3.25, 6.5, title, bold=True)
        g = frame(c, (0, 255), (-0.95, 1.75), (x0 + 0.35, 1.2, x0 + 6.15, 6.1))
        line(c, g, 0, 0, 255, 0, hue="muted")
        c.path([tuple(p) for p in g.pts(k, y)], color=ANALYTE, width=0.9)
        for at in (70, 130, 200):
            x = g(at, 0)[0]
            c.arrow((x, 1.15), (x, 1.75), color="muted", width=0.9)
        say(c, x0 + 3.25, 0.65, "256 places; the arrows show the three lines", small=True, hue="muted")
