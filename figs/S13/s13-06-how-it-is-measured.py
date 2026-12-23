"""S13, Chapter 6, fig:tea-how-it-is-measured. Light of three wavelengths meets a thin vapour of sodium. Only one frees electrons."""

import math

from _s13 import electron, page
from _s13_06 import HC, PRICES
from _s13_lines import colour

from chb.figlib import FULL, figure, tint

WAVES = ((589, "yellow"), (400, "violet"), (230, "beyond violet"))
E = [HC / w for w, _ in WAVES]
assert [f"{e:.1f}" for e in E] == ["2.1", "3.1", "5.4"] and E[1] < PRICES["Na"][0] < E[2]


@figure("s13-06-how-it-is-measured", size=(FULL, 2.9), kind="apparatus",
        alt="Three closed tubes with a thin vapour of sodium between two plates. Into the first falls yellow light of 589 "
            "nanometres, with 2.1 electronvolts in each packet, and there is no current. Into the second falls violet light of 400 "
            "nanometres, with 3.1 electronvolts, and there is no current. Into the third falls light of 230 nanometres that no eye "
            "sees, with 5.4 electronvolts. Two atoms there have lost an electron, and a current flows.")
def measure(c):
    page(c, FULL, 2.9)
    for k, (w, name) in enumerate(WAVES):
        x = 0.35 + 4.4 * k
        ink = colour(w) if w > 380 else "#6D28D9"
        if w == 589:
            ink = "#A16207"
        c.text((x + 1.95, 6.9), f"{name}, {w} nm")
        n = [0.02 * i for i in range(0, 91)]
        c.path([(x + u, 6.15 + 0.13 * math.sin(2 * math.pi * u * 589 / w / 0.62)) for u in n], color=ink, width=1.3)
        c.arrow((x + 1.82, 6.05), (x + 1.95, 5.2), color=ink, width=1.2)
        c.rounded_rect(x, 2.6, x + 3.9, 5.1, 0.35, color="ink", width=1.0, fill=tint("#CA8A04", 0.9))
        for y in (2.95, 4.75):
            c.segment((x + 0.6, y), (x + 3.3, y), color="ink", width=2.0)
        spots = ((0.9, 3.5), (1.75, 4.2), (2.5, 3.45), (3.1, 4.15))
        for i, (u, v) in enumerate(spots):
            ion = k == 2 and i in (1, 2)
            c.circle((x + u, v), 0.24, color="ink", width=0.7, fill="white")
            if ion:
                c.segment((x + u - 0.12, v), (x + u + 0.12, v), color="#BE123C", width=1.4)
                c.segment((x + u, v - 0.12), (x + u, v + 0.12), color="#BE123C", width=1.4)
                electron(c, x + u + 0.5, v + (0.3 if i == 1 else -0.12), 0.1)
        c.text((x + 1.95, 2.0), f"{E[k]:.1f} eV in each packet")
        c.text((x + 1.95, 1.25), "a current flows" if k == 2 else "no current", color="ink" if k == 2 else "mutedtext")
    c.text((6.73, 0.45), "The price for one electron is 5.1 eV.")
