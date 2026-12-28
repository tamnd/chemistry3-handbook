"""M3, Chapter 9, fig:lum-wishes. Three ways to fill the bands: insulator, metal, clear conductor."""

from _m3_09 import BACK, CERAMIC, ELECTRON, FILL, METAL, RIGHT, cross, hook, page, panel, ray, rect, words

from chb.figlib import FULL, figure

H = 2.9
COLOURS = "real"


def levels(c, x0, x1, y0, y1, full):
    """A band from y0 to y1 with lines, dark up to the height `full`."""
    rect(c, x0, y0, x1, y1, colour="muted", width=0.8, fill="#FFFFFF", layer=BACK)
    if full > y0:
        rect(c, x0, y0, x1, full, colour=None, width=0, fill="#8FB0E8", layer=BACK)
    k = y0 + 0.1
    while k < y1 - 0.04:
        c.segment((x0, k), (x1, k), color="ink" if k < full else "muted", width=1.2 if k < full else 0.6, layer=FILL)
        k += 0.14


@figure("m3-09-two-wishes-that-fight", size=(FULL, H), kind="drawing",
        alt="Three pairs of bands. Insulator: a full lower band, a wide gap, an empty upper band; light passes, no current. Metal: one band filled half way; the light is thrown back, a current flows. Clear conductor: a "
            "full lower band, a wide gap, and an upper band with a thin layer of free electrons at its floor; light passes and a current flows.")
def wishes(c):
    page(c, FULL, H)
    for i, name in enumerate(("insulator", "metal", "clear conductor")):
        x0 = 0.2 + 4.45 * i
        panel(c, x0, 0.2, x0 + 4.15, 7.15, name, (CERAMIC, METAL, RIGHT)[i])
        a, b = x0 + 0.5, x0 + 1.9
        if i == 1:
            levels(c, a, b, 2.3, 5.9, 4.0)
            ray(c, [(x0 + 3.65, 5.3), (b + 0.12, 4.75), (x0 + 3.65, 4.2)], width=2.4)
        else:
            levels(c, a, b, 2.3, 3.4, 3.4)
            levels(c, a, b, 5.0, 6.2, 5.28 if i == 2 else 5.0)
            c.path([(a + 0.25, 3.45), (a + 0.25, 4.95)], color="ink", width=0.8, arrow="<->")
            words(c, a + 0.38, 4.2, "wide gap", pos="right", gap=0)
            ray(c, [(x0 + 2.2, 4.65), (x0 + 4.0, 4.65)], width=2.4)
        if i:
            words(c, x0 + 2.05, 2.95 if i == 1 else 5.55, ["free", "electrons"], pos="right", gap=0, colour=ELECTRON)
        for j, (word, good) in enumerate((("light passes", i != 1), ("a current flows", i > 0))):
            y = 1.45 - 0.62 * j
            (hook if good else cross)(c, x0 + 0.75, y, 0.15)
            words(c, x0 + 1.1, y, word if good else ("no light passes" if j == 0 else "no current"), pos="right", gap=0)
