"""S14, Chapter 11, fig:gia-sizes-in-nanometres. From an atom to a hair, on a scale in steps of ten."""

import math

from _s14_11 import LONE, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

X0, STEP = 1.15, 1.95                                # cm at 0.1 nm, cm for a factor of ten


def at(nm):
    return X0 + STEP * (math.log10(nm) + 1)


@figure("s14-11-sizes-in-nanometres", size=(FULL, 2.0), kind="graph",
        alt="A scale from 0.1 nm to 100,000 nm in steps of ten. A carbon atom 0.15 nm, C60 1 nm, nanoparticles from 1 to 100 nm as a band, viruses from 20 to 300 nm, and a hair at 60,000 to 80,000 nm.")
def sizes(c):
    page(c, FULL, 2.0)
    y = 1.35
    for k in range(-1, 6):
        x = at(10.0 ** k)
        c.segment((x, y - 0.1), (x, y + 0.1), width=1.0)
        c.text((x, y - 0.42), STRUT + (("0.1", "1", "10", "100", "1000", "10,000", "100,000")[k + 1]))
    c.arrow((0.4, y), (13.3, y), width=1.2)
    c.text((6.75, 0.35), STRUT + "width in nm")
    for lo, hi, h, words, colour in ((1, 100, 2.05, "nanoparticles", MARK), (20, 300, 3.0, "viruses", "#7C3AED"), (60000, 80000, 2.05, "a hair", LONE)):
        a, b = at(lo), at(hi)
        c.polygon([(a, h - 0.2), (b, h - 0.2), (b, h + 0.2), (a, h + 0.2)], fill=tint(colour, 0.75), color=colour, width=1.0)
        c.text(((a + b) / 2, h + 0.48) if hi > 1000 or lo == 20 else ((a + b) / 2, h), STRUT + words, color=colour)
    for nm, words, h in ((0.154, "a carbon atom", 2.35), (1.0, r"C$_{60}$", 3.0)):
        x = at(nm)
        c.segment((x, y + 0.05), (x, h - 0.12), color="muted", width=0.7)
        c.circle((x, h), 0.11, fill="#30363D", color="white", width=0.4)
        c.text((x, h + 0.42), STRUT + words)
