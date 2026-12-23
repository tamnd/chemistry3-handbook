"""O2, Chapter 4, fig:gri-hydride-pair. Hydrogen with no electron, with one and with two."""

from _o2 import IN, OUT, page, tint
from _o2_04 import GREY, say

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-04-hydride-with-its-pair", size=(FULL, H), kind="drawing",
        alt="Three hydrogen atoms in a row. The proton H plus is a bare small dot with no electron, and it takes a pair. The hydrogen atom has one electron in a pale cloud. The hydride ion H minus has "
            "two electrons in a larger cloud, and it brings a pair.")
def pair(c):
    page(c, FULL, H)
    y = 2.75
    for x, n, r, formula, name, does, colour in (
            (2.3, 0, 0.0, r"\mathrm{H^+}", "proton", "takes a pair", OUT), (6.73, 1, 0.62, r"\mathrm{H^\bullet}", "hydrogen atom", "has one electron", GREY),
            (11.15, 2, 0.95, r"\mathrm{H^-}", "hydride", "brings its pair", IN)):
        if r:
            c.circle((x, y), r, color=colour, width=0.8, fill=tint(colour, 0.82))
        c.circle((x, y), 0.13, color=colour, width=0.8, fill=colour)
        for s in ((0.0, 0.0),) if n == 1 else ((-0.15, 0.0), (0.15, 0.0)) if n else ():
            c.circle((x + s[0], y + (0.38 if n == 1 else 0.55)), 0.065, color="ink", fill="ink", width=0.3)
        c.label((x, 1.35), formula, pos="center", color=colour)
        say(c, x, 0.85, name)
        say(c, x, 0.35, does, "mutedtext")
    for x in (4.45, 8.95):
        c.arrow((x - 0.6, y), (x + 0.6, y), color="ink", width=0.9)
        say(c, x, y + 0.35, "one electron", "mutedtext", size="footnotesize")
