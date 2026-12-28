"""P8, Chapter 8: the tension, the current and the scattered light against the amount of soap, each with its bend."""

from _p8_08 import BACK, EDGE, FULL, SEAT, TENSION, curve, dot, figure, page, plot, poly, rect, says, tint, words

LOW, HIGH = 6.5, 9.2                         # the range of the six methods in the table of the page


@figure("p8-08-three-kinks", size=(FULL, 2.75), kind="graph",
        alt="Three graphs against the amount of soap, each with the same upright band from 6.5 to 9.2 millimoles per litre. Left, "
            "measured: the surface tension falls from 49 to 40 millinewtons per metre and then stays nearly level. Middle, drawn: the current "
            "rises on a straight line and goes on less steeply after the band. Right, drawn: the scattered light stays near zero and "
            "rises after the band.")
def three(c):
    page(c, FULL, 2.75)
    boxes = [(0.85, 1.55, 4.2, 5.35), (5.4, 1.55, 8.6, 5.35), (9.85, 1.55, 13.0, 5.35)]
    titles = ("the pull of the surface", "the current", "the scattered light")
    at = plot(c, boxes[0], (3, 80), (30, 60), (5, 10, 20, 50), (30, 40, 50, 60), "soap, mmol/L", "mN/m", logx=True)
    for x, y in TENSION:
        dot(c, at(x, y), r=2.0)
    ats = [at] + [plot(c, b, (0, 20), (0, 10), (0, 5, 10, 15, 20), (), "soap, mmol/L") for b in boxes[1:]]
    for k, (f, b) in enumerate(zip(ats, boxes, strict=True)):
        x0, x1 = f(LOW, 30)[0], f(HIGH, 30)[0]
        rect(c, x0, b[1], x1, b[3], None, 0, tint(SEAT, 0.75), BACK)
        words(c, (b[0] + b[2]) / 2, 6.55, titles[k])
    poly(c, ats[1], [(0, 0), (8.2, 6.2), (20, 9.6)], EDGE, 1.8)
    curve(c, ats[2], lambda x: 0.3 + 0.35 * (0.5 * ((x - 8.2) + ((x - 8.2) ** 2 + 1.2) ** 0.5)) ** 1.25, 0, 20, EDGE, 1.8)
    says(c, 4.2, 0.35, "measured")
    says(c, 8.6, 0.35, "drawn")
    says(c, 13.0, 0.35, "drawn")
