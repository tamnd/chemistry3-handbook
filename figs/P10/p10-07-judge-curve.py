"""P10, Chapter 7, the milestone page. A piece of the curve to draw on."""

from _p10_07 import GREY, INK, draw_curve, height, page, says, words

from chb.figlib import BACK, FULL, figure

H = 3.6
X0, X1, Y0, Y1 = 1.55, 13.1, 1.15, 8.35


@figure("p10-07-judge-curve", size=(FULL, H), kind="graph",
        alt="The curve IntCal20 from 500 to 100 BC on a fine grid of ten years by ten years, with its own doubt as a grey band. The radiocarbon age falls from about 2,410 to 2,160 in 340 BC, climbs to about 2,240 near 265 BC and falls again to about 2,100.")
def draw(c):
    page(c, FULL, H)

    def at(y, v):
        return X0 + (X1 - X0) * (y + 500) / 400, Y0 + (Y1 - Y0) * (v - 2040) / 420

    for y in range(-500, -99, 10):
        c.segment(at(y, 2040), at(y, 2460), color=GREY if y % 50 == 0 else "light", width=0.6 if y % 50 == 0 else 0.4, layer=BACK)
        if y % 50 == 0:
            words(c, *(p - q for p, q in zip(at(y, 2040), (0, 0.3), strict=True)), str(-y))
    for v in range(2040, 2461, 10):
        c.segment(at(-500, v), at(-100, v), color=GREY if v % 50 == 0 else "light", width=0.6 if v % 50 == 0 else 0.4, layer=BACK)
        if v % 50 == 0:
            words(c, X0 - 0.15, at(-500, v)[1], f"{v:,}", pos="left")
    draw_curve(c, at, -500, -100, step=1, colour=INK, width=1.6)
    words(c, X0 - 0.9, 8.75, "radiocarbon age BP", pos="right", colour="mutedtext")
    words(c, (X0 + X1) / 2, 0.42, "year BC", colour="mutedtext")
    says(c, 13.35, 0.2, "drawn from IntCal20")


assert round(height(-330)[0]) == 2163 and round(height(-260)[0]) == 2236
