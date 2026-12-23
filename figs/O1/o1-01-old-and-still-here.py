"""O1, Chapter 1, fig:car-bread. A loaf of bread from a tomb in Egypt."""

from _o1_01 import CENTRE, STRUT, page

from chb.figlib import FULL, figure, photo

COLOURS = "real"
W = round(0.8 * FULL, 2)


@figure("o1-01-old-and-still-here", size=(W, 1.75), aspect="auto", kind="photograph",
        alt="A flat, round, brown loaf of bread with a row of small holes along its edge. It is dry and has a few cracks, and its form is whole.")
def bread(c):
    page(c, W, 1.75)
    photo.show(c, photo.read("photos/bread-loaf-egypt"), width=5.6, at=(0.1, 4.35), bar=False, credit=False)
    for k, (words, colour) in enumerate((("bread, 21 cm wide", "ink"), ("from a dry tomb in Thebes", "ink"), ("about 3500 years in air", CENTRE), ("Metropolitan Museum of", "mutedtext"), ("Art, 36.3.73, public domain", "mutedtext"))):
        c.text((6.0, 3.95 - 0.55 * k - (0.45 if k > 2 else 0)), STRUT + words, pos="right", gap=0, color=colour)
