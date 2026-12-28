"""M3, Chapter 9, fig:lum-one-face. The share that one face against air throws back, against the index."""

from _m3_09 import CERAMIC, INDEX, curve, dot, face, page, plot, words

from chb.figlib import FULL, figure

H = 2.95
COLOURS = "real"
SHOWN = {"ice": (-0.5, 0.75), "water": (-0.1, 1.2), "window glass": (0.12, -0.34), "table salt": (0.45, 1.0), "sapphire": (0.14, -0.26), "zinc oxide": (0.14, -0.26),
         "diamond": (0.14, -0.26), "rutile": (0.14, -0.26), "silicon": (-0.1, 0.35)}


@figure("m3-09-one-face-throws-back", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of light that one face against air throws back, in percent, against the index from 1 to 4.2. The curve starts at zero, reaches 2 percent at 1.33, 4.3 at 1.52, 17 at "
            "2.4 and 36 at 4. Dots on the curve: ice, water, window glass, table salt, sapphire, zinc oxide, diamond, rutile and silicon.")
def one(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.25, 12.7, 6.35), (1, 4.2), (0, 40), (1, 1.5, 2, 2.5, 3, 3.5, 4), (0, 10, 20, 30, 40), "refractive index", "thrown back by one face, in percent", grid=True)
    curve(c, at, lambda n: 100 * face(n), 1, 4.2, colour=CERAMIC)
    for k, (dx, dy) in SHOWN.items():
        x, y = at(INDEX[k], 100 * face(INDEX[k]))
        dot(c, x, y)
        if abs(dy) > 0.4:
            c.segment((x, y + 0.12), (x + dx, y + dy - 0.17), color="muted", width=0.6)
            words(c, x + dx, y + dy, k, pos="left" if k == "silicon" else "center" if k in ("water",) else "left" if k == "ice" else "center", gap=0)
        else:
            words(c, x + dx, y + dy, k, pos="left" if k == "silicon" else "right", gap=0)
