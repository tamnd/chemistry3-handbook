"""Q1, Chapter 1, fig:col-opening. A pan, a drop and a crystal, and the time that their innermost electrons would last."""

from _q1 import GREY, STRUT, page, tint
from _q1_01 import LIFE

from chb.figlib import FULL, figure

FE, O, NA, CL = (LIFE * 1e-12 / z ** 4 for z in (26, 8, 11, 17))
assert abs(FE - 3.4e-17) < 0.05e-17 and abs(O - 3.8e-15) < 0.05e-15 and abs(NA - 1.06e-15) < 0.01e-15 and abs(CL - 1.9e-16) < 0.05e-16


@figure("q1-01-opening-lives-of-things", size=(FULL, 2.3), kind="story", aspect="auto",
        alt="An iron pan, a drop of water and a crystal of salt on a table. Under each one stands a time in seconds: 3.4 times ten "
            "to the minus 17 for iron, 3.8 times ten to the minus 15 for the oxygen of the water, 1.9 times ten to the minus 16 for "
            "the chlorine of the salt. Under the times: they were there yesterday.")
def opening(c):
    page(c, FULL, 2.3)
    y = 2.35
    c.segment((0.3, y), (13.2, y), color="ink", width=1.2)
    c.polygon([(0.3, y), (13.2, y), (13.2, y - 0.14), (0.3, y - 0.14)], fill=tint(GREY, 0.7), color=None)
    # the pan from the side
    c.path([(0.9, y + 1.0), (1.2, y + 0.08), (1.4, y + 0.02), (3.1, y + 0.02), (3.3, y + 0.08), (3.6, y + 1.0)], closed=True,
           fill="#374151", color="ink", width=1.0)
    c.path([(3.52, y + 0.86), (4.6, y + 1.35), (4.72, y + 1.22), (3.45, y + 0.62)], closed=True, fill="#374151", color="ink", width=1.0)
    c.segment((0.98, y + 0.9), (3.5, y + 0.9), color=tint(GREY, 0.4), width=0.8)
    # the drop, flat on the table
    pts = [(6.75 + 0.95 * (1 - t) * s, y + 0.02 + 0.75 * (1 - (1 - t) ** 2) ** 0.8) for s, rng in ((1, range(0, 21)), (-1, range(20, -1, -1)))
           for t in (k / 20 for k in rng)]
    c.path(pts, closed=True, fill=tint("#1D4ED8", 0.75), color="#1D4ED8", width=1.0)
    c.path([(6.3, y + 0.35), (6.42, y + 0.52), (6.6, y + 0.61)], color="white", width=1.6)
    # the crystal
    x, w, d = 10.2, 1.25, 0.45
    c.polygon([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], fill=tint(GREY, 0.85), color="ink", width=0.9)
    c.polygon([(x, y + w), (x + w, y + w), (x + w + d, y + w + d), (x + d, y + w + d)], fill=tint(GREY, 0.95), color="ink", width=0.9)
    c.polygon([(x + w, y), (x + w + d, y + d), (x + w + d, y + w + d), (x + w, y + w)], fill=tint(GREY, 0.7), color="ink", width=0.9)
    for u, name, time, who in ((2.25, "iron pan", r"3.4 \times 10^{-17}\,\mathrm{s}", "iron"),
                               (6.75, "drop of water", r"3.8 \times 10^{-15}\,\mathrm{s}", "oxygen"),
                               (11.05, "crystal of salt", r"1.9 \times 10^{-16}\,\mathrm{s}", "chlorine")):
        c.text((u, 1.9), STRUT + name, pos="center")
        c.label((u, 1.3), time, pos="center", color="#BE123C")
        c.text((u, 0.75), STRUT + f"inner electrons of {who}", pos="center", size="footnotesize", color=GREY)
    c.text((6.75, 0.2), "and all three were there yesterday", pos="center")
