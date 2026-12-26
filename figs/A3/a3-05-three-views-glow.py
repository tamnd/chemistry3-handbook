"""A3, Chapter 5, fig:glw-three-views. The shimmer, one molecule with two photons, and two bands."""

from _a3_05 import BACK, FULL, GLOW, IN, LAMP, bottle, graph, light_in, light_out, molecule, page, photon, rect, words

from chb.figlib import figure


@figure("a3-05-three-views-glow", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. Left: a bottle with a blue left edge, with light from the left. Middle: a molecule of two flat "
            "rings; a photon with short waves comes in from above, and one with longer waves goes out to the lower right. "
            "Right: a graph from 300 to 550 nanometres with a violet curve for the light that goes in, highest at 348, and a "
            "blue curve for the light that comes out, highest at 450.")
def fig(c):
    page(c, FULL, 2.7)
    words(c, 2.0, 6.4, "What you see")
    words(c, 6.6, 6.4, "What a molecule does")
    words(c, 11.2, 6.4, "What one measures")
    rect(c, 1.0, 1.2, 3.2, 5.6, color=None, fill="#334155", k=0.55, layer=BACK)
    bottle(c, 2.1, 1.25, 0.95, 4.0)
    for y in (2.0, 2.8, 3.6):
        c.arrow((0.15, y), (1.25, y), color=LAMP, width=1.0)
    words(c, 2.1, 0.7, "a blue edge")
    molecule(c, 6.6, 3.4, 0.5, bright=True)
    photon(c, (5.0, 5.6), (6.2, 4.1), wave=0.24)
    photon(c, (7.2, 2.8), (8.5, 1.7), color=GLOW, wave=0.36)
    words(c, 5.75, 5.6, "one photon in", pos="right", color=IN)
    words(c, 6.6, 1.2, "a smaller one out", color=GLOW)
    f = graph(c, (9.7, 1.6, 13.0, 5.0), (300, 550), (0, 1.1), (350, 450, 550), (), "wavelength / nm", "light", over=0.15)
    f.curve(lambda x: light_in(x), 300, 405, color=IN, width=1.8)
    f.curve(lambda x: light_out(x), 375, 550, color=GLOW, width=1.8)
    words(c, *f(330, 1.08), "in", color=IN)
    words(c, *f(500, 1.0), "out", color=GLOW)
