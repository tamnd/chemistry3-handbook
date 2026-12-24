"""F6, Chapter 1, fig:fcm-blue-lattice. The square of four oxygen atoms round a copper ion, and the four silicon atoms that hold it.

A plan of the neighbours, not a cut through the crystal: which silicon is joined with which is not drawn."""

import math

from _f6_01 import BLUE, GREY, WIDE, figure, page, say, tint

from chb.figlib import particles


@figure("f6-01-blue-lattice", size=(WIDE, 2.7), aspect="auto", kind="structure",
        alt="In the middle a copper ion, with four oxygen atoms at the corners of a flat square around it. Each oxygen atom is joined to a silicon atom further out, and each silicon atom has "
            "three more oxygen atoms, where the silicate goes on.")
def lattice(c):
    page(c, WIDE, 2.7)
    x, y = 3.75, 3.42
    p = lambda a, r: (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
    corners = [p(a, 1.15) for a in (45, 135, 225, 315)]
    c.polygon(corners, color=BLUE, fill=tint(BLUE, 0.75), width=1.4)
    for a in (45, 135, 225, 315):
        o, si = p(a, 1.15), p(a, 2.2)
        c.segment((x, y), o, color="ink", width=1.4)
        c.segment(o, si, color="ink", width=1.4)
        for b in (-75, 0, 75):
            q = (si[0] + 0.98 * math.cos(math.radians(a + b)), si[1] + 0.98 * math.sin(math.radians(a + b)))
            e = (si[0] + 1.55 * math.cos(math.radians(a + b)), si[1] + 1.55 * math.sin(math.radians(a + b)))
            c.segment(si, q, color="ink", width=1.4)
            c.segment(q, e, color=GREY, width=1.0, dash="dashed")
            particles.molecule(c, q, "O", 0.24)
        particles.molecule(c, o, "O", 0.24)
        particles.molecule(c, si, "Si", 0.3, show="symbol")
    particles.molecule(c, (x, y), "Cu^2+", 0.4, show="symbol")
    c.path([(x + 1.0, y), (7.55, y)], color=BLUE, width=0.9)
    say(c, 7.65, y + 0.21, ["a flat square of", "four oxygen atoms"], pos="right", color=BLUE)
    c.path([(p(45, 2.2)[0] + 0.33, p(45, 2.2)[1] + 0.02), (7.55, 5.2)], color=GREY, width=0.8)
    say(c, 7.65, 5.41, ["silicon, with four", "oxygen atoms"], pos="right")
    say(c, 7.65, 1.5, ["dashed: here the", "silicate goes on"], pos="right", color=GREY)
