"""B1, Chapter 8, fig:mmk-slide-fit. The runs for three pairs of numbers, each with its sum of squares. Still picture of a model to move."""

import numpy as np
from _b1 import page
from _b1_08 import BRAKE, KM, RMAX, RUN, dot, lowest, samples, say, share, squares
from chb.figlib import FULL, figure


@figure("b1-08-slide-the-fit", size=(FULL, 2.7), kind="graph",
        alt="Three graphs with the same 29 dots and five computed runs. Left, with K M 7, several curves miss the dots. In the middle, with 16.4, the curves pass the dots. Right, with 30, "
            "the curves of the weak runs begin too low. The sums of the squares are 0.048, 0.009 and 0.033.")
def draw(c):
    page(c, FULL, 2.7)
    w, h, y0 = 3.95, 3.3, 2.05
    t = 210 * np.linspace(0, 1, 70) ** 1.3
    for k, km in enumerate((7.0, KM, 30.0)):
        rmax = lowest(lambda r, km=km: squares(km, r), 0.2, 1.6)
        total = squares(km, rmax)
        assert abs(total - (0.048, 0.00938, 0.0334)[k]) < 0.0015 and (k != 1 or abs(rmax - RMAX) < 0.001), (km, rmax, total)
        x0 = 0.65 + k * 4.3

        def at(p, q, x0=x0):
            return x0 + w * p / 210, y0 + h * q
        c.path([(x0, y0 + h), (x0, y0), (x0 + w, y0)], width=1.0)
        c.segment(at(0, 1), at(210, 1), color="light", width=0.7)
        if k == 0:
            say(c, at(0, 0), "0", "left", gap=2)
            say(c, at(0, 1), "1", "left", gap=2)
        for v in (0, 100, 200):
            say(c, at(v, 0), f"{v}", "below", gap=2)
        for s0, colour in RUN.items():
            c.path([at(v, share(s0, v, km, rmax, BRAKE)) for v in t], color=colour, width=1.4)
        for s0, v, x in samples():
            dot(c, at(v, x), RUN[s0], 0.075)
        c.text((x0 + w / 2, y0 + h + 0.95), rf"$K_\mathrm{{M}} = {km:.3g}$ mmol/L")
        c.text((x0 + w / 2, y0 + h + 0.45), rf"$r_\mathrm{{max}} = {rmax:.2f}$ mmol/(L min)")
        say(c, (x0 + w / 2, 0.45), f"sum of squares {total:.3f}", "center")
    say(c, (6.9, 1.1), "time in minutes", "center", "mutedtext")
