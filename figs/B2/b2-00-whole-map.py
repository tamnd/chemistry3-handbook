"""B2, Tables, fig:b2-whole-map. The whole map of the volume, with the number of the chapter on each street."""

import math

from _b2 import STRUT, page
from _b2_map import HEIGHT, STREETS, WIDTH, Map, way
from chb.figlib import figure

# where the number stands: the part of the street, how far along it from 0 to 1, and the shift in cm (a short arrow has its number beside it)
SPOTS = {"food": [(0, 0.5, 0.35, 0), (1, 0.5, -0.35, 0), (2, 0.5, 0.35, 0)], "glycolysis": [(0, 0.5, -0.35, 0), (1, 0.5, 0.35, 0)], "fermentation": [(0, 0.5, 0, 0.38)],
         "to-acetyl": [(0, 0.35, 0.35, 0)], "circle": [(0, 0.5, 0.35, 0), (1, 0.5, 0, 0.3)], "fats": [(0, 0.55, 0, 0)], "ketones": [(0, 0.35, 0, 0)], "nitrogen": [(0, 0.5, 0.35, 0)],
         "amino-carbon": [(0, 0.45, 0, 0), (1, 0.45, 0, 0)], "trays": [(0, 0.5, -0.12, 0.33)], "electrons": [(1, 0.5, 0, 0)], "protons": [(0, 0.5, 0.35, 0)],
         "synthase": [(0, 0.5, 0.35, 0), (1, 0.5, 0, 0.32)], "light": [(0, 0.5, 0, 0)], "calvin": [(0, 0.45, 0, 0), (1, 0.5, 0, 0.32)], "store": [(0, 0.5, 0, 0.3)], "back": [(0, 0.5, 0, 0), (1, 0.5, 0.35, 0)]}


def along(pts, t):
    """The point at the share t of the way."""
    parts = [math.dist(a, b) for a, b in zip(pts, pts[1:], strict=False)]
    rest = t * sum(parts)
    for (a, b), d in zip(zip(pts, pts[1:], strict=False), parts, strict=True):
        if rest <= d:
            return a[0] + (b[0] - a[0]) * rest / d, a[1] + (b[1] - a[1]) * rest / d
        rest -= d
    return pts[-1]


@figure("b2-00-whole-map", size=(WIDTH, HEIGHT), kind="map",
        alt="The map of metabolism with all streets in colour and a chapter number on each. 1: protein, sugar and fat come in. 5: glucose 6-phosphate to two trioses to pyruvate. 6: pyruvate to lactate and alcohol. 7: pyruvate to the acetyl group and round the citric acid cycle, with carbon dioxide leaving. "
            "8: fatty acids to the acetyl group, and from there to ketone bodies. 9: amino acids to urea, and their carbon to pyruvate and the acetyl group. 10: electrons to the respiratory chain and to oxygen. 11: protons back through the ATP synthase. 12: light and carbon dioxide to sugar in the leaf. 13: glycogen, and the way from pyruvate back to sugar.")
def f(c):
    page(c, WIDTH, HEIGHT)
    Map(c, lit=tuple(STREETS))
    for street, spots in SPOTS.items():
        parts, chapter, ink = STREETS[street]
        for k, t, dx, dy in spots:
            p = parts[k]
            x, y = along(way(p[0], p[-1], p[1:-1]), t)
            x, y = x + dx, y + dy
            c.circle((x, y), 0.2, fill="white", color=ink, width=1.0)
            c.text((x, y), rf"\textbf{{{chapter}}}", size="tiny", color=ink, gap=0)
