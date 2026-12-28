"""P5, Chapter 13, fig:sky-saturated. The right side of the bite for 280 and for 560 ppm."""

from _p5_13 import BACK, BITE, COOL, FULL, WARM, Frame, base, figure, page, say, says, side, stop, tint

H = 2.6


@figure("p5-13-saturated-is-not-finished", size=(FULL, H), kind="graph",
        alt="The temperature of the last stop from the middle of the band to 110 per centimetre beside it. Both curves lie on one flat bottom of about 217 kelvin up to 45. Then both rise to 288, the solid one for 280 at 76, the dashed one for 560 at 84. The narrow piece between them is shaded.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 110), (205, 295), (1.3, 0.95, 12.8, 5.4))
    x = [0.5 * k for k in range(221)]
    a, b = [[stop(p, d)[1] for d in x] for p in (280, 560)]
    piece = [k for k in range(221) if a[k] > b[k] + 0.05 and x[k] > 30]
    c.polygon([f(x[k], a[k]) for k in piece] + [f(x[k], b[k]) for k in reversed(piece)], color=None, fill=tint(BITE, 0.7), layer=BACK)
    c.path([f(*p) for p in zip(x, a, strict=True)], color=COOL, width=1.6)
    c.path([f(*p) for p in zip(x, b, strict=True)], color=WARM, width=1.6, dash="dashed")
    say(c, *(f(56, 262)), "280 ppm", pos="left", color=COOL)
    say(c, *(f(73, 252)), "560 ppm", color=WARM)
    say(c, *(f(73, 236)), "what a doubling changes", color=BITE)
    c.arrow(f(72.4, 236), f(62.5, 243), color=BITE, width=0.8)
    say(c, *(f(22, 226)), "black for both: nearly no change", pos="center", size="footnotesize", color="mutedtext")
    base(c, f, "distance from the middle, cm⁻¹", range(0, 101, 20))
    side(c, f, "", (220, 240, 260, 280))
    say(c, 0.2, 6.1, "temperature of the last stop, K")
    says(c, 13.2, 6.1, "calculated with the small model")
