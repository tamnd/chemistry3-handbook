"""P1, Chapter 5, fig:lin-lab-setup. The box of the home lab, seen from above: a slit and a paper scale in one short wall, a
diffraction film with 500 slits in a millimetre in the other one, and a camera behind it. The film sends a wavelength to the
angle with d sin(angle) = wavelength, so the camera sees it at L tan(angle) on the scale."""

import math

from _p1_05 import colour, glass

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

LONG, D = 300.0, 2000.0                                 # mm from the scale to the film; nm between two slits


def place(w):
    """The place on the scale, in mm from the slit, of light with the wavelength w in nm."""
    return LONG * math.tan(math.asin(w / D))


SEEN = ((450.0, "blue"), (546.07, "green"), (650.0, "red"))
assert [round(place(w)) for w, _ in SEEN] == [69, 85, 103]


@figure("p1-05-lab-setup", size=(FULL, 3.1), kind="apparatus",
        alt="A box seen from above. A lamp stands on the left. Its light goes through a slit in the left wall, near the lower "
            "corner, and straight on to a film in the right wall, 300 millimetres away. A paper scale runs from the slit up "
            "the left wall. Dashed lines join the film to the places of blue at 69, green at 85 and red at 103 millimetres "
            "on the scale. Behind the film stands a phone with its camera at the film.")
def lab_setup(c):
    k = 8.2 / LONG                                      # drawing units for 1 mm
    x0, x1 = 3.0, 3.0 + LONG * k
    low, high = -30 * k, 150 * k                        # the slit is at height 0
    for a, b in (((x0 - 0.1, low - 0.1), (x0, -0.05)), ((x0 - 0.1, 0.05), (x0, high + 0.1)),
                 ((x1, low - 0.1), (x1 + 0.1, -0.14)), ((x1, 0.14), (x1 + 0.1, high + 0.1)),
                 ((x0, low - 0.1), (x1, low)), ((x0, high), (x1, high + 0.1))):
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=None, fill="#6B7280")
    c.polygon([(x0, 0), (x0 + 0.13, 0), (x0 + 0.13, 130 * k), (x0, 130 * k)], color="ink", width=0.4, fill="#FFFFFF")
    for t in range(0, 131, 10):
        c.segment((x0, t * k), (x0 + (0.13 if t % 50 == 0 else 0.08), t * k), color="ink", width=0.5)
    c.circle((0.75, 0), 0.42, color="ink", width=0.9, fill="#FFF7D6")
    c.text((0.75, -0.45), "lamp, half a", pos="below", gap=2, size="footnotesize")
    c.text((0.75, -0.75), "metre away", pos="below", gap=2, size="footnotesize")
    c.arrow((1.25, 0), (x1 - 0.1, 0), color="ink", width=0.9)
    c.rounded_rect(x1 + 0.1, -0.16, x1 + 0.16, 0.16, 0.02, color="ink", width=0.7, fill=glass(0.6), layer=BACK)
    for w, name in SEEN:
        y = place(w) * k
        c.segment((x0 + 0.13, y), (x1, 0), color=colour(w), width=1.2, dash="dashed")
        c.circle((x0 + 0.13, y), 0.07, color=None, fill=colour(w))
        c.text((x0 - 0.2, y), name, pos="left", gap=2)
    c.text((x0 - 0.2, 118 * k), "paper scale", pos="left", gap=2)
    c.segment((x0 - 0.18, 118 * k), (x0 + 0.02, 118 * k), color="ink", width=0.5)
    c.text((x0 - 0.15, 0.12), "slit", pos="above left", gap=0)
    c.rounded_rect(x1 + 0.3, -1.5, x1 + 0.55, 0.45, 0.05, color="ink", width=0.8, fill=glass(0.8), layer=BACK)
    c.circle((x1 + 0.27, 0), 0.08, color="ink", width=0.7, fill="#1F2937")
    c.text((x1 + 0.65, -0.55), "phone", pos="right", gap=3)
    c.text((x1 + 0.2, 0.75), "film", pos="right", gap=3)
    c.segment((x1 + 0.25, 0.68), (x1 + 0.14, 0.18), color="ink", width=0.5)
    ph.dimension(c, (x0, low - 0.6), (x1, low - 0.6), r"L = 300\,\mathrm{mm}")
