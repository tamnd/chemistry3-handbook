"""S1, Chapter 4, fig:wet-coat-two-reasons. What is waterproof, what bends, and what is both."""

from _s1 import Art, hoops, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-coat-two-reasons", size=(FULL, 3.0), kind="drawing",
        alt="Two hoops that share a part. In the blue hoop with the word waterproof are a glass and a metal pan. In the orange hoop with the word bends are a violet shirt and a sheet of paper. In the part of both hoops are a green rubber boot and a red plastic sheet.")
def coat_two_reasons(c):
    page(c, FULL, 3.0)
    hoops(c, ((4.6, 3.3, 4.5, 3.15), (8.86, 3.3, 4.5, 3.15)), ("waterproof", "bends"))
    for name, m, x, y, s in (("glass", "glass", 2.0, 3.6, 1.0), ("pan", "metal", 1.95, 1.6, 0.85), ("boot", "rubber", 6.6, 3.45, 0.95), ("sheet", "plastic", 6.73, 1.1, 0.88),
                             ("shirt", "cloth", 11.2, 3.45, 1.0), ("sheet", "paper", 11.2, 1.1, 0.88)):
        thing(Art(c, (x, y), s), name, m)
