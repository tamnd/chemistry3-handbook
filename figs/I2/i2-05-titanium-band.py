"""I2, Chapter 5, fig:hue-titanium. The band of titanium(III) with six water as a model, and a photograph of such a solution."""

from _i2_05 import AIMS, Strip, band, colour, light, page, square, tint
from _i2_numbers import GAP, nanometres
from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i2-05-titanium-band", size=(FULL, 2.5), aspect="auto", kind="spectrum",
        alt="Left: a broad hill above the axis from 400 to 700 nm, with its top at 493 nm, and below it the rainbow behind such a solution: violet and red are left. Below it two pink "
            "squares, computed for a thin and a thick layer. Right: a photograph of a test tube with a deep blue-violet solution.")
def titanium_band(c):
    page(c, FULL, 2.5)
    gap = GAP["[Ti(H2O)6]3+"][0]
    a, s = band(gap), Strip(c, 0.5, 8.0)
    s.curve(2.6, 5.4, a, 1.05, color=AIMS, fill=tint(AIMS, 0.85))
    c.segment((0.5, 2.6), (8.0, 2.6), color="muted", width=0.8)
    x = s.x(nanometres(gap))
    c.segment((x, 2.6), (x, 5.3), color=light(493), width=1.6, dash="dashed")
    c.text((x, 5.85), r"\strut top at 493 nm", gap=0)
    s.rainbow(1.95, 2.5, 10 ** -(1.6 * a))
    s.ticks(1.9)
    c.text((0.5, 0.6), r"\strut computed colour:", pos="right", gap=0, color="muted")
    for k, (depth, words) in enumerate(((0.6, "thin"), (2.0, "thick"))):
        square(c, 4.2 + 2.2 * k, 0.6, colour(10 ** -(depth * a)), 0.75)
        c.text((4.75 + 2.2 * k, 0.6), r"\strut " + words, pos="right", gap=0)
    p = photo.read("photos/titanium-three-violet")
    wide = 4.8 * p.width / p.height
    photo.show(c, p, wide, at=(8.8, 5.9), bar=False, credit=False)
    c.text((8.8 + wide / 2, 0.6), r"\strut the photograph", gap=0, color="muted")
