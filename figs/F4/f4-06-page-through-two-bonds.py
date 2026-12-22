"""F4, Chapter 6, fig:dep-plane. The page goes through the centre and two of its bonds. One bond is left on each side."""

import math

import numpy as np
from _f4_06 import CLAY, balls, page

from chb.figlib import WIDE, figure, tint

COLOURS = "real"
S = math.sqrt
PLACES = {"CH3": (-S(2 / 3), -S(1 / 3), 0.0), "COOH": (S(2 / 3), -S(1 / 3), 0.0), "NH2": (0.0, S(1 / 3), S(2 / 3)), "H": (0.0, S(1 / 3), -S(2 / 3))}


@figure("f4-06-page-through-two-bonds", size=(WIDE, 2.45), aspect="auto", kind="molecule-3d",
        alt="A clay model on a sheet of paper that goes through the grey centre, the black ball and the red ball. Beside it the "
            "same model from the edge of the sheet: the blue ball is on the side of the eye and the white ball on the far "
            "side, both at the same angle to the sheet.")
def page_through_two_bonds(c):
    vs = [np.array(v) for v in PLACES.values()]
    assert all(abs(a @ b + 1 / 3) < 1e-9 for i, a in enumerate(vs) for b in vs[:i])
    page(c, WIDE, 2.45)
    sheet = [(-1.35, -1.15, 0), (1.35, -1.15, 0), (1.35, 1.25, 0), (-1.35, 1.25, 0)]
    from chb.figlib import models
    s = 1.35
    o = np.array([2.9, 3.05])
    c.path([o + s * models.view(p, 35, 12)[:2] for p in sheet], closed=True, fill=tint("accent", 0.88), color="muted", width=0.6, layer=0)
    balls(c, o, PLACES, scale=s, turn=35, tilt=12, veil=("H",))
    c.text((2.9, 0.55), "the sheet goes through three balls", color="mutedtext")
    o = np.array([8.5, 2.75])
    c.segment(o + (0, -1.6), o + (0, 1.75), color=tint("accent", 0.6), width=3.0)
    x, y = 6.1, 3.3
    c.path([(x - 0.26, y), (x, y + 0.16), (x + 0.26, y), (x, y - 0.16)], closed=True, width=0.8, fill="white")
    c.circle((x + 0.08, y), 0.09, n=24, fill="ink", color=None)
    balls(c, o, {k: (v[2] * -1, v[1], 0.0) if k in ("NH2", "H") else (0.0, v[1], 0.5 if k == "COOH" else -0.5) for k, v in PLACES.items()
                 if k != "CH3"}, scale=s)
    c.text((8.5, 0.55), "the same, from the edge", color="mutedtext")
    assert len(CLAY) == 4
