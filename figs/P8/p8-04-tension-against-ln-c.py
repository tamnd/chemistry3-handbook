from _p8_04 import EDGE, FULL, GREY, REPEL, TENSION, curve, figure, fit, math, page, plot, quad, words

COLOURS = "real"


@figure("p8-04-tension-against-ln-c", size=(FULL, 2.95), kind="graph",
        alt="The tension of water with sodium dodecyl sulfate against the concentration on a logarithmic scale from 1 to 100 millimoles "
            "per litre. The points fall on a straight line from 48.8 at 4.9 to 41 at 8, then turn sharply and fall only a little, to 36.8 "
            "at 76. The window up to 7.6 is shaded, and its line meets the tension of clean water, 72, at 1.2.")
def tension(c):
    page(c, FULL, 2.95)
    at = plot(c, (1.2, 1.2, 9.0, 6.4), (1, 100), (30, 75), [1, 2, 5, 10, 20, 50, 100], [30, 40, 50, 60, 70],
              xlabel="concentration, mmol/L (each step to the right multiplies)", ylabel="tension, mN/m", logx=True)
    pts = [(math.log(x), y) for x, y in TENSION if x < 7.6]
    k, b = fit(pts)
    assert len(pts) == 8 and round(k, 1) == -16.9
    meets = math.exp((72 - b) / k)
    assert round(meets, 1) == 1.2
    (x0, y0), (x1, y1) = at(4.6, 30), at(7.6, 75)
    quad(c, x0, y0, x1, y1, EDGE, 0.88)
    c.segment(at(1, 72), at(100, 72), color=GREY, width=0.9, dash="dashed")
    words(c, at(100, 72)[0], at(100, 72)[1] - 0.27, "clean water", pos="left", colour=GREY)
    curve(c, at, lambda x: k * math.log(x) + b, meets, 7.6, REPEL, 1.6, log=True)
    curve(c, at, lambda x: k * math.log(x) + b, 7.6, 14, REPEL, 1.0, dash="dashed", log=True)
    for x, y in TENSION:
        c.point(at(x, y), color=EDGE, r=2.4)
    words(c, (x0 + x1) / 2, y0 + 0.3, "window", colour=EDGE)
    for i, t in enumerate(("8 points below 7.6 mmol/L", "slope: −16.9 mN/m for", "each step of 1 in $\\ln c$", "area: 0.49 nm² for each", "molecule (factor 2)")):
        words(c, 9.35, 5.2 - 0.48 * i, t, pos="right", colour=REPEL if i else "ink")
