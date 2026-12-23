"""O1, Chapter 2, fig:drw-three-views. A tablet that bubbles: what you see, the particles, and the group in the drawing."""

import numpy as np
from _o1_02 import KINDS, glow, record, skeleton
from chb.figlib import FULL, figure, style
from chb.figlib import particles as ch

COLOURS = "real"
ACID, ION = record("ethanoic-acid"), record("ethanoate")
# the balls of ethanoic acid and of its ion on paper: symbol, x, y
D = 0.78
FLAT = [("C", 0.0, 0.0), ("C", D, 0.0), ("O", D * 1.5, D * 0.87), ("O", D * 1.5, -D * 0.87), ("H", -0.62, 0.0), ("H", 0.0, 0.62), ("H", 0.0, -0.62)]
SHAPES = {"CH3COO-": FLAT, "CH3COOH": [*FLAT, ("H", D * 1.5 + 0.62, -D * 0.87 - 0.1)],
          "HCO3-": [("C", 0.0, 0.0), ("O", 0.0, D), ("O", -D * 0.87, -D / 2), ("O", D * 0.87, -D / 2), ("H", D * 0.87 + 0.6, -D / 2 - 0.15)]}


W, H = 4.1, 4.2


@figure("o1-02-three-views-tablet", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of a tablet that bubbles. First a glass of water with a tablet and bubbles. Then the particles: a molecule of an "
            "acid and an ion HCO3 minus become the ion of the acid, a molecule of water and a molecule of carbon dioxide. Then the "
            "drawings: in the acid the group COOH is marked, and in the ion the group COO minus.")
def three_views_tablet(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    see.polygon([(0.9, 3.4), (0.9, 0.5), (3.2, 0.5), (3.2, 3.4)], fill="#D7E7F2", color=None)
    see.path([(0.9, 3.9), (0.9, 0.5), (3.2, 0.5), (3.2, 3.9)], color="ink", width=1.2)
    see.rounded_rect(1.45, 0.55, 2.65, 0.85, 0.1, fill="white", color="muted", width=0.9)
    rng = np.random.default_rng(5)
    put = []
    while len(put) < 34:
        x, y, r = rng.uniform(1.2, 2.9), rng.uniform(1.0, 3.3), rng.uniform(0.04, 0.1)
        if all(np.hypot(x - a, y - b) > r + s + 0.05 for a, b, s in put):
            put.append((x, y, r))
    for x, y, r in put:
        see.circle((x, y), r, fill="white", color="#7A9BB5", width=0.6)

    before, after = {"CH3COOH": 1, "HCO3-": 1}, {"CH3COO-": 1, "H2O": 1, "CO2": 1}
    ch.conserved(before, after)
    kw = {"r": 0.25, "shapes": SHAPES}
    ch.molecule(do, (1.05, 3.4), "CH3COOH", **kw)
    ch.molecule(do, (3.05, 3.4), "HCO3-", **kw)
    do.text((3.65, 3.95), "$-$")
    do.arrow((W / 2, 2.6), (W / 2, 2.1), color="ink", width=1.1)
    ch.molecule(do, (0.8, 1.2), "CH3COO-", **kw)
    do.text((1.55, 1.75), "$-$")
    ch.molecule(do, (2.1, 0.75), "H2O", **kw)
    ch.molecule(do, (3.3, 1.35), "CO2", **kw)

    red = KINDS["acid"].colour
    d = skeleton(symbols, ACID, (1.35, 3.4), 0.62)
    glow(symbols, d, (2, 3, 4), red)
    symbols.text((2.45, 3.4), "$+$")
    symbols.text((3.2, 3.4), r"$\mathrm{HCO_3^-}$")
    symbols.arrow((W / 2, 2.6), (W / 2, 2.1), color="ink", width=1.1)
    d = skeleton(symbols, ION, (1.0, 1.2), 0.62)
    glow(symbols, d, (2, 3, 4), red)
    symbols.text((2.1, 1.2), "$+$")
    symbols.text((3.2, 1.5), r"$\mathrm{H_2O}$")
    symbols.text((3.2, 0.85), r"$\mathrm{CO_2}$")
