"""A3, Chapter 7, fig:ift-glow. One sample with green and with near infrared light."""

import numpy as np
from _a3_07 import DISTURB, GREEN, NEAR, foothold, frame, model, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("a3-07-glow-covers-raman", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Two spectra of one sample. Left, with light of 532 nanometres, a high glow fills the picture and the lines are only noise on its back. Right, with light of 785 nanometres, the glow is low and four lines stand on it.")
def glow_covers_raman(c):
    page(c, FULL, 2.9)
    model(c, 13.3, 7.05)
    places = [(620, 0.5), (992, 1.0), (1180, 0.4), (1600, 0.6)]
    s = np.linspace(400, 1900, 501)
    for k, (x0, nm, size, glow, hue) in enumerate(((0.1, 532, 640, 100000, GREEN), (6.85, 785, 136, 360, NEAR))):
        rng = np.random.default_rng(5 + k)
        lines = size * sum(h * np.exp(-(((s - at) / 9) ** 2)) for at, h in places)
        y = lines + glow * (0.75 + 0.25 * np.exp(-(((s - 1400) / 700) ** 2)))
        y = y + rng.normal(0, 1, len(s)) * np.sqrt(y) * 0.75
        panel(c, x0, 0.1, x0 + 6.5, 6.7)
        say(c, x0 + 3.25, 6.25, f"with light of {nm} nm", bold=True, hue=hue)
        g = frame(c, (400, 1900), (0, 1.1 * y.max()), (x0 + 0.4, 1.45, x0 + 6.1, 5.8))
        pts = [tuple(p) for p in g.pts(s, y)]
        c.polygon([tuple(g(400, 0)), *pts, tuple(g(1900, 0))], fill=tint(DISTURB, 0.85), color=None, width=0)
        c.path(pts, color="ink", width=0.8)
        foothold(c, g, (500, 1000, 1500), drop=0.32)
        say(c, x0 + 3.25, 0.55, "from the laser, waves per centimetre", small=True, hue="muted")
        say(c, x0 + 3.25, 3.0 if k == 0 else 2.2, "glow", hue=DISTURB)
