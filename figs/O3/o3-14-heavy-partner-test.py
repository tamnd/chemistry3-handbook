"""O3, Chapter 14: heavy partner test."""

from _o3_14_draw import FULL, page, A, B, FILL, GREY, lines, model, np, tag, tint, words, figure


@figure("o3-14-heavy-partner-test", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Two computed spectra. Above, a fast pair of forms with one heavy hydrogen: two lines that lie 30 ppm apart. "
            "Below, one ion with a bridge: two lines that lie less than 10 ppm apart.")
def heavy_partner_test(c):
    page(c, FULL, 2.9)
    g = np.linspace(-30, 30, 1201)
    at = lambda v: 6.7 + v / 30 * 5.2
    for y, d, say, ink, t in ((4.25, 30.0, ["a fast pair:", "30 ppm"], A, "A"), (1.35, 5.0, ["one ion:", "below 10 ppm"], B, "B")):
        e = 1 / (1 + ((g - d / 2) / 0.45) ** 2) + 1 / (1 + ((g + d / 2) / 0.45) ** 2)
        c.path([(at(v), y + 1.9 * h) for v, h in zip(g, e, strict=True)], color=ink, width=1.4)
        tag(c, t, 0.45, y + 1.45)
        lines(c, 0.2, y + 0.55, say, ink, "right")
    c.polygon([(at(-5), 1.35), (at(5), 1.35), (at(5), 3.75), (at(-5), 3.75)], fill=tint(B, 0.88), color=None, layer=FILL)
    words(c, at(5) + 0.15, 3.45, "the limit of 10 ppm that was measured", "mutedtext", "right")
    c.arrow((at(-15), 0.85), (at(15), 0.85), color=GREY, width=0.8, both=True)
    words(c, 6.7, 0.5, "30 ppm", GREY)
    model(c, 13.3, 0.5)
