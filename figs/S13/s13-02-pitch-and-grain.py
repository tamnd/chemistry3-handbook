"""S13, Chapter 2, fig:foi-pitch. A gold atom as wide as a football pitch is long. The nucleus is then a lentil, and on this
page, where the pitch is 9 cm long, it is 0.0005 cm wide: no dot can show it, so there is an arrow and no dot."""

import math

from _s13 import ELECTRON, page
from _s13_02 import cloud

from chb.figlib import BACK, FULL, figure, tint

RATIO = 18300
assert abs(100_000 / RATIO - 5.5) < 0.05        # mm of nucleus for 100 m of atom
GREEN = "#3F7D3A"


@figure("s13-02-pitch-and-grain", size=(FULL, 2.95), kind="drawing",
        alt="A football pitch from above, 100 m long, with a round cloud of blue dots over it that is as wide as the pitch is long. An "
            "arrow points to the centre spot: here is the nucleus, as wide as a lentil, 5.5 mm. No dot is drawn there.")
def pitch(c):
    page(c, FULL, 2.95)
    x, y, w, h = 4.4, 3.85, 6.6, 4.3
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=tint(GREEN, 0.72), color=GREEN, width=0.8, layer=BACK)
    white = {"color": "white", "width": 1.4}
    c.segment((x, y - h / 2), (x, y + h / 2), **white)
    c.circle((x, y), 0.6, **white)
    for s in (-1, 1):
        c.path([(x + s * w / 2, y - 1.3), (x + s * (w / 2 - 1.08), y - 1.3), (x + s * (w / 2 - 1.08), y + 1.3), (x + s * w / 2, y + 1.3)], **white)
        c.path([(x + s * w / 2, y - 0.6), (x + s * (w / 2 - 0.36), y - 0.6), (x + s * (w / 2 - 0.36), y + 0.6), (x + s * w / 2, y + 0.6)], **white)
    c.circle((x, y), w / 2, color=ELECTRON, width=0.7, dash="dashed")
    cloud(c, x, y, w / 2, 300, 4, 0.03, 0.6)
    c.arrow((8.9, 5.3), (x + 0.08, y + 0.03), color="ink", width=1.1)
    c.text((8.9, 5.4), "nucleus: a lentil,", pos="right", gap=3)
    c.text((8.9, 4.95), "5.5 mm wide", pos="right", gap=3)
    c.text((8.9, 3.3), "atom: 100 m wide", pos="right", gap=3, color=ELECTRON)
    c.arrow((x, 0.32), (x + w / 2, 0.32), color="muted", width=0.8)
    c.arrow((x, 0.32), (x - w / 2, 0.32), color="muted", width=0.8)
    c.text((x + w / 2 + 0.1, 0.32), "100 m", pos="right", gap=3, color="muted")
