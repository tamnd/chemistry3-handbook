"""P5, Chapter 4, fig:shk-blue. How much light pure water takes from 400 to 800 nm, with the steps of the O-H bond."""

from _p5_04 import (
    FULL,
    GREY,
    MARK,
    Frame,
    across,
    figure,
    math,
    page,
    say,
    says,
    upright,
    visible,
)

H = 2.9
POPE = {400: 0.0066, 450: 0.0092, 500: 0.0204, 550: 0.0565, 600: 0.2224, 650: 0.340, 700: 0.624}     # 1/m, pope1997
KOU = {725: 1.49, 750: 2.85, 800: 2.25}                                                              # 1/m, kou1993


@figure("p5-04-blue-of-water", size=(FULL, H), kind="graph",
        alt="The absorption of pure water for each metre against the wavelength from 400 to 800 nanometres, on a scale of powers of ten. It is smallest in the blue at 400 to 450, about 0.007 to 0.009, and climbs to 0.34 in the red at 650 and to 2.9 at 750. The numbers 6, 5 and 4 stand at 515, 606 and 750 nanometres for the steps of the O-H bond. A strip under the axis shows the colours.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (390, 810), (-2.5, 0.9), (1.7, 1.75, 12.9, 6.4))
    upright(c, f, (), "absorption, 1/m")
    for t in (0.01, 0.1, 1):
        c.segment(f(390, math.log10(t)), f(810, math.log10(t)), color="light", width=0.6)
        c.tick(f(390, math.log10(t)), (1, 0))
        say(c, *(f(390, math.log10(t)) - (0.12, 0)), f"{t:g}", pos="left")
    for nm in range(390, 780, 5):
        a, b = f(nm, -2.5), f(nm + 5.4, -2.5)
        c.polygon([(a[0], a[1] - 0.24), (b[0], a[1] - 0.24), (b[0], a[1]), (a[0], a[1])], color=visible(nm + 2), width=0, fill=visible(nm + 2))
    across(c, f, (400, 500, 600, 700, 800), "wavelength, nm", gap=0.5)
    pts = [f(nm, math.log10(v)) for nm, v in sorted((POPE | KOU).items())]
    c.polyline(pts, color=GREY, width=1.0)
    for p in pts:
        c.circle(p, 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
    for n, nm, up in ((6, 515, -0.75), (5, 606, 0.15), (4, 750, 0.8)):
        x, y = f(nm, up)
        if n > 4:
            c.segment((x, y - 0.25), (x, y - 0.9), color=GREY, width=0.8, dash="dotted")
        say(c, x, y, f"{n} steps", pos="center", size="normalsize")
    says(c, 7.2, 0.25, "measured")
