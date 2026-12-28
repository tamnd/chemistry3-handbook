"""P8, Chapter 11, fig:dlv-opening. The brown water of the Río de la Plata ends at the sea."""

from _p8_11 import MARK, page, words

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("p8-11-opening-river-mouth", size=(FULL, 3.2), kind="photograph",
        alt="Photograph from a satellite. A wide river mouth full of brown water lies between green land. Buenos Aires stands at the upper "
            "left on its shore and Montevideo in the middle of the picture. Beyond Montevideo the brown water ends at a dark sea.")
def opening(c):
    page(c, FULL, 3.2)
    p = photo.show(c, photo.read("photos/rio-de-la-plata-mud"), 13.2, (0.13, 8.05), credit=False)
    c.label(p.p((205, 330)), "Buenos Aires", pos="below", math=False, halo=True)
    c.label(p.p((1085, 325)), "Montevideo", pos="above", math=False, halo=True)
    c.label(p.p((700, 300)), "brown water", pos="center", math=False, halo=True)
    c.label(p.p((1270, 690)), "clear sea", pos="center", math=False, halo=True)
    a, b = p.p((60, 910)), p.p((503, 910))
    c.segment(a, b, color="white", width=4.5, layer=MARK)
    c.segment(a, b, color="ink", width=1.8, layer=MARK)
    c.label(((a[0] + b[0]) / 2, a[1]), "100 km", pos="above", math=False, halo=True)
    words(c, 0.13, 0.26, "Photograph: NASA, public domain", pos="right", size="small", colour="mutedtext")
