"""A3, Chapter 7, fig:ift-two-travels. One gas, two pictures."""

import math

import numpy as np
from _a3_07 import ANALYTE, foothold, frame, model, page, panel, say, seen, under
from chb.figlib import FULL, figure


@figure("a3-07-problem-two-travels", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Two spectra of the same gas between 2100 and 2150 per centimetre. In A there is one smooth hill. In B there are 13 narrow lines, each 4 per centimetre from the next, under the same hill.")
def problem_two_travels(c):
    page(c, FULL, 2.6)
    model(c, 13.3, 6.3)
    lines = [(2101 + 4 * k, math.exp(-(((k - 6) / 4.5) ** 2))) for k in range(13)]
    for x0, name, far in ((0.1, "A", 0.1), (6.85, "B", 2.0)):
        panel(c, x0, 0.1, x0 + 6.5, 5.95)
        say(c, x0 + 0.4, 5.5, name, bold=True)
        g = frame(c, (2090, 2160), (0, 1.12), (x0 + 0.4, 1.45, x0 + 6.1, 5.1))
        top = float(seen(lines, far, np.linspace(2090, 2160, 2801)).max())
        under(c, g, lambda v, f=far, t=top: seen(lines, f, v) / t, ANALYTE, 0.82, n=2200 if name == "B" else 300, width=1.2)
        foothold(c, g, (2100, 2110, 2120, 2130, 2140, 2150), drop=0.32)
        say(c, x0 + 3.25, 0.55, "waves in one centimetre", small=True, hue="muted")
