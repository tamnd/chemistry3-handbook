"""F3, Chapter 12, fig:awt-problem-close-masses. The same relative doubt of an atomic weight, turned into the share of the heavy isotope:
lithium and thallium."""

from _f3_12 import HEAVY, MEAN, OTHER, tint
from _f3_12_end import LITHIUM, R_WEIGHING, THALLIUM, heavy_share

from chb.figlib import FULL, figure


@figure("f3-12-problem-close-masses", size=(FULL, 2.7), kind="graph", panels=2,
        alt="Two graphs of the share of the heavy isotope against the atomic weight, both straight lines from 0 to 1. (a) Lithium, from 6.015 to 7.016: "
            "a thin band at 6.94 leads to a thin band of the share. (b) Thallium, from 202.97 to 204.97: a wide band at 204.38 leads to a band of "
            "the share from 0.60 to 0.81.")
def close_masses(canvases):
    wide, high = 7.0, 4.6
    for c, name, pair, a, ticks in ((canvases[0], "lithium", LITHIUM, 6.94, (6.2, 6.6, 7.0)), (canvases[1], "thallium", THALLIUM, 204.38, (203, 204, 205))):
        d = pair[1] - pair[0]

        def f(m, s, start=pair[0], d=d):
            return 0.3 + wide * (m - start) / d, high * s

        lo, hi = a * (1 - R_WEIGHING), a * (1 + R_WEIGHING)
        s0, s1 = heavy_share(lo, pair), heavy_share(hi, pair)
        c.polygon([f(lo, 0), f(hi, 0), f(hi, s1), f(lo, s0)], fill=tint(OTHER, 0.6), color=OTHER, width=0.2)
        c.polygon([(0, high * s0), f(lo, s0), f(hi, s1), (0, high * s1)], fill=tint(HEAVY, 0.6), color=HEAVY, width=0.2)
        c.arrow((0, 0), (0, high + 0.5), width=0.8)
        c.arrow((0, 0), (wide + 0.9, 0), width=0.8)
        for t in ticks:
            c.tick(f(t, 0), (0, 1))
            c.text((f(t, 0)[0], -0.42), str(t), size="footnotesize")
        for t in (0, 0.5, 1):
            c.tick((0, high * t), (1, 0))
            c.text((-0.25, high * t), str(t), pos="left", gap=0, size="footnotesize")
        c.path([f(pair[0], 0), f(pair[1], 1)], color=MEAN, width=1.2)
        c.text((-0.2, high + 0.95), f"share of the heavy isotope, {name}", pos="right", gap=0)
        c.text((wide + 0.9, -1.1), "atomic weight", pos="left", gap=0)
