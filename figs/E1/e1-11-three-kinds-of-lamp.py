"""E1, Chapter 11, fig:led-three-kinds-of-lamp. A glowing wire, a tube with gas and powder, a crystal."""

import math

from _e1 import page, polar
from _e1_11 import LIGHT, box, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-three-kinds-of-lamp", size=(FULL, 2.1), kind="drawing",
        alt="Three lamps. Left: a round glass with a coiled wire that glows. Middle: a tube with a gas; an atom sends out light that the eye cannot see, "
            "and a white powder on the glass turns it into light that one can see. Right: a small crystal on a sheet of metal that shines.")
def three_lamps(c):
    page(c, FULL, 2.1)
    x, y = 1.9, 3.35
    c.path([polar((x, y), a, 1.25) for a in range(-65, 246, 5)] + [(x - 0.45, 1.75), (x + 0.45, 1.75)], closed=True, color="ink", width=1.0, fill="#FFFBEB")
    box(c, x - 0.42, 1.3, x + 0.42, 1.75, fill="#A1A1AA")
    for s in (-1, 1):
        c.segment((x + 0.2 * s, 1.75), (x + 0.6 * s, 3.45), color="muted", width=0.9)
    pts = [(x - 0.6 + 1.2 * k / 160, 3.45 + 0.17 * math.sin(2 * math.pi * 9 * k / 160)) for k in range(161)]
    c.path(pts, color="#EA580C", width=1.6)
    words(c, x, 0.55, "a wire that glows")
    x = 6.75
    c.rounded_rect(x - 2.05, 2.3, x + 2.05, 4.3, 0.25, color="ink", width=1.0, fill="#F8FAFC")
    for yy in (2.38, 4.1):
        c.path([(x - 1.95, yy), (x + 1.95, yy), (x + 1.95, yy + 0.12), (x - 1.95, yy + 0.12)], closed=True, color=None, fill="#A1A1AA")
    c.circle((x - 1.15, 3.2), 0.27, fill="#CBD5E1", color="ink", width=0.8)
    c.text((x - 1.15, 3.2), "Hg", size="footnotesize")
    photon(c, (x - 0.8, 3.28), (x + 0.35, 4.05), LIGHT["violet"], amp=0.07, waves=6)
    photon(c, (x + 0.5, 4.32), (x + 0.95, 5.15), LIGHT["warm"], waves=2)
    words(c, x + 0.85, 2.95, ["the eye does", "not see this"], size="footnotesize")
    words(c, x - 1.0, 4.75, "white powder", size="footnotesize")
    words(c, x, 0.55, "a tube with gas and powder")
    x = 11.6
    box(c, x - 1.35, 1.7, x + 1.35, 2.1, fill="#A1A1AA")
    c.path([(x - 0.5, 2.1), (x + 0.5, 2.1), (x + 0.5, 2.55), (x - 0.5, 2.55)], closed=True, color=LIGHT["blue"], width=1.0, fill=tint(LIGHT["blue"], 0.6))
    for a, q in ((125, -0.35), (90, 0.0), (55, 0.35)):
        photon(c, (x + q, 2.7), polar((x + q, 2.7), a, 1.5), LIGHT["blue"], waves=4)
    words(c, x, 0.55, "a crystal that shines")
