from _p8_04 import ATTRACT, EDGE, FULL, GREY, REPEL, figure, math, page, quad, words

COLOURS = "real"
ROWS = ((2.4e-5, "weight of the layer", REPEL), (0.06, "pull of a ripple", ATTRACT), (100, "to flatten a 1 cm wave", EDGE))


@figure("p8-04-error-oil-calms-by-weight", size=(0.95 * FULL, 2.0), kind="graph",
        alt="A scale with powers of ten, from a hundred-thousandth of a pascal to a thousand pascals, with three bars. The weight of the "
            "layer reaches 0.000024 pascals. The pull of a stretched ripple reaches 0.06 pascals. To press a wave of 1 centimetre flat needs "
            "100 pascals.")
def weight(c):
    page(c, 0.95 * FULL, 2.0)
    x0, step, y = 4.25, 0.95, 1.05

    def at(p):
        return x0 + step * (math.log10(p) + 5)

    for k in range(-5, 4):
        x = x0 + step * (k + 5)
        c.segment((x, y - 0.08), (x, 4.35), color=GREY, width=0.5, dash="dotted")
        c.text((x, y - 0.4), f"$10^{{{k}}}$")
    c.arrow((x0, y), (x0 + 8.35 * step, y), width=1.2)
    words(c, x0 + 4 * step, 0.22, "pressure, Pa", colour=GREY)
    for i, (p, name, colour) in enumerate(ROWS):
        h = 3.75 - 1.0 * i
        quad(c, x0, h - 0.27, at(p), h + 0.27, colour, 0.35)
        words(c, x0 - 0.15, h, name, pos="left")
        words(c, at(p) + 0.12, h, ("0.000024", "0.06", "100")[i], pos="right", colour=colour)
