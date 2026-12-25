"""A3, Chapter 7, fig:ift-choose-laser. Four lasers and one sample that glows: signal, glow and what is left of the line."""

import math

from _a3_07 import ANALYTE, DISTURB, RIGHT, frame, line, model, page, say, tint
from chb.figlib import FULL, figure


@figure("a3-07-choose-the-laser", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Four pairs of bars for the lasers 532, 633, 785 and 1064 nanometres. The blue bar of the line gets shorter from left to right, 160, 80, 34 and 10. The orange bar of the glow gets shorter much faster, 4000, 743, 59 and 1. "
            "Below stands how far the line rises out of the noise: 2.5, 2.8, 3.5 and 3.1.")
def choose_the_laser(c):
    page(c, FULL, 2.9)
    model(c, 13.3, 7.05)
    g = frame(c, (0, 4), (0, 4), (2.6, 2.2, 13.1, 6.4))
    for p in range(5):
        line(c, g, 0, p, 4, p)
        say(c, 2.4, g(0, p)[1], ("1", "10", "100", "1000", "10,000")[p], pos="left", small=True, hue="muted")
    say(c, 0.1, 6.95, "photons counted", pos="right", small=True, hue="muted")
    for k, nm in enumerate((532, 633, 785, 1064)):
        size, glow = 10 * (1064 / nm) ** 4, 4000 * math.exp(-(nm - 532) / 60)
        for x, v, hue in ((k + 0.32, size, ANALYTE), (k + 0.68, glow, DISTURB)):
            top = max(math.log10(max(v, 1)), 0.03)
            c.polygon([tuple(g(x - 0.15, 0)), tuple(g(x + 0.15, 0)), tuple(g(x + 0.15, top)), tuple(g(x - 0.15, top))], fill=tint(hue, 0.45 if hue == ANALYTE else 0.75), color=hue, width=1.1)
            say(c, g(x, 0)[0], g(0, top)[1] + 0.24, f"{max(v, 0.6):.0f}", small=True, hue=hue)
        x = g(k + 0.5, 0)[0]
        say(c, x, 1.75, f"{nm} nm", bold=True)
        say(c, x, 0.75, f"{size / math.sqrt(size + glow):.1f}", bold=True, hue=RIGHT if nm == 785 else "ink")
    say(c, 2.4, 1.75, "laser", pos="left", small=True, hue="muted")
    say(c, 2.4, 0.95, "line over", pos="left", small=True, hue="muted")
    say(c, 2.4, 0.55, "its noise", pos="left", small=True, hue="muted")
    c.segment((0.1, 1.35), (13.3, 1.35), color="light", width=0.8)
