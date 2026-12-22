"""F3, Chapter 5, fig:bud-type-b. Three sources of a type B uncertainty: a flask, a certificate, a line in a table."""

from _f3_05 import MEAN, READ

from chb.figlib import FULL, figure, tint
from chb.figlib import glass


@figure("f3-05-type-b", size=(FULL, 2.4), kind="drawing",
        alt="Three things side by side. A volumetric flask with the print 100 millilitres, plus or minus 0.08. A sheet with the title "
            "certificate: standard mass, 50.0012 grams, u equal to 0.0003 grams. A piece of a table with temperatures and densities, "
            "20 degrees and 0.9982.")
def type_b(c):
    glass.volumetric_flask(c, (3, 0), 100, 100, READ)
    c.text((6.4, 3.9), "100 mL", pos="right", gap=0, color=MEAN)
    c.text((6.4, 2.6), "±0.08 mL", pos="right", gap=0, color=MEAN)
    c.text((6.4, 9.2), "the maker", pos="right", gap=0)
    x = 16
    c.polygon([(x, 0), (x + 10.5, 0), (x + 10.5, 14), (x, 14)], width=1.0, fill="white")
    c.text((x + 5.2, 12.5), "CERTIFICATE")
    for y, words in ((9.9, "standard mass"), (8.2, "no. 7, steel")):
        c.text((x + 5.2, y), words, color="muted")
    c.text((x + 5.2, 5.2), "50.0012 g")
    c.text((x + 5.2, 3.0), "u = 0.0003 g", color=MEAN)
    x = 31
    c.polygon([(x, 0), (x + 11, 0), (x + 11, 14), (x, 14)], width=1.0, fill="white")
    c.polygon([(x, 11), (x + 11, 11), (x + 11, 14), (x, 14)], width=1.0, fill=tint("muted", 0.8))
    c.text((x + 2.6, 12.5), "°C")
    c.text((x + 7.6, 12.5), "g/mL")
    for i, (t, v) in enumerate(((19, "0.9984"), (20, "0.9982"), (21, "0.9980"))):
        y = 9.2 - 2.2 * i
        c.text((x + 2.6, y), str(t))
        c.text((x + 7.6, y), v)
    c.text((x + 5.5, 1.8), "all ±0.0001", color=MEAN)
