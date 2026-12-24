"""B1, Chapter 10, fig:swe-family. Glucose, mannose, galactose and fructose in the beta form, with what differs in colour."""

from _b1 import page
from _b1_10 import OTHER, Chair, Flat, heading, say
from chb.figlib import FULL, figure

H = 3.3


@figure("b1-10-field-family-of-glucose", size=(FULL, H), kind="structure",
        alt="Four rings. Glucose: a chair with all groups flat. Mannose: the same chair, but the OH group of carbon 2 stands upright, in colour. Galactose: the OH group of carbon 4 stands upright, in colour. Fructose: a flat ring of five with the ring oxygen atom, carbon 2 with an OH group and a CH2OH group in colour, and carbon 3, 4 and 5 as in glucose.")
def f(c):
    page(c, FULL, H)
    for x, y, name, words, sugar, k in ((3.3, 6.15, "glucose", "the measure", "glc", None), (10.1, 6.15, "mannose", "carbon 2 the other way", "man", 2),
                                        (3.3, 2.0, "galactose", "carbon 4 the other way", "gal", 4)):
        heading(c, x, y + 1.95, name)
        say(c, x, y - 1.6, words, OTHER if k else "ink")
        Chair(c, x, y, sugar, size=1.08, numbers=True, colours={k: OTHER} if k else None)
    heading(c, 10.1, 3.95, "fructose")
    say(c, 10.1, 0.4, "C=O at carbon 2, a ring of five", OTHER)
    Flat(c, 10.1, 2.2, "frf", size=1.15, numbers=True, colours={2: OTHER})
