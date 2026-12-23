"""P4, Chapter 12, fig:cro-test. The line of the test for three partners. The points are invented, with a fixed seed."""

from _p4_12 import ACT, FULL, RT, WAY, UNDER, frame, np, page, tint

from chb.figlib import figure

SLOPE = 3 / (8 * RT) * 1e-3 / 1000 * 1e10        # in 10^-10 mol s/L for each mPa s
ACTS = (("a slow act", 1e9), ("a middle act", 4e9), ("a fast act", 1e11))


@figure("p4-12-viscosity-test", size=(FULL, 2.5), kind="graph",
        alt="Three graphs with the same axes, one over k against the viscosity, each with a line and five rings. The slope is the same in all three. With a "
            "slow act the line starts at 10, with a middle act at 2.5, and with a fast act close to zero.")
def test(c):
    page(c, FULL, 2.5)
    assert round(SLOPE, 1) == 1.5
    rng = np.random.default_rng(5)
    eta = np.array([0.9, 1.6, 2.6, 3.7, 4.7])
    for i, (words, act) in enumerate(ACTS):
        x0 = 1.05 + 4.4 * i
        f = frame(c, (0, 5), (0, 20), (x0, 1.15, x0 + 3.1, 5.0))
        start = 1e10 / act
        c.polygon([f(0, 0), f(5, 0), f(5, start), f(0, start)], color=None, fill=tint(ACT, 0.85), layer=UNDER)
        c.polygon([f(0, start), f(5, start), f(5, start + 5 * SLOPE)], color=None, fill=tint(WAY, 0.85), layer=UNDER)
        f.axes(r"\eta", r"1/k", "", "", xticks=(0, 2, 4), yticks=(0, 5, 10, 15, 20), over=0.2)
        f.curve(lambda e, s=start: s + SLOPE * e, 0, 5, color="ink", width=1.8)
        y = start + SLOPE * eta + rng.normal(0, 0.28, 5)
        for e, v in zip(eta, y, strict=True):
            f.point(e, v, hollow=True, r=2.4)
        c.text((x0 + 1.55, 6.0), words)
        f.point(0, start, color=ACT, r=2.8)
    c.text((1.35, 1.95), "act", pos="right", gap=0, color=ACT)
    c.text((x0 + 2.2, 1.45), "way", pos="right", gap=0, color=WAY)
    c.label((0.1, 0.2), r"1/k\ \text{in}\ 10^{-10}\ \mathrm{L^{-1}\,mol\,s},\quad \eta\ \text{in}\ \mathrm{mPa\,s}", pos="right", gap=0, size="footnotesize", color="muted")
