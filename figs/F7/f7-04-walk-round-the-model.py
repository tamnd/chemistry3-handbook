"""F7, Chapter 4, fig:mtb-walk. The round table with two chairs, and the model as each of them sees it."""

import math

import numpy as np
from _f7 import MIRROR, _spot, page
from _f7_04 import DARK, PAPER, PLACE, SHADE, hydrogen, polar

from chb.figlib import FULL, figure, models, molecules

TILT, SCALE = 14, 1.45


@figure("f7-04-walk-round-the-model", size=(FULL, 2.3), kind="molecule-3d",
        alt="Left, a round table from above with ammonia on it. One chair stands at place 1, on the right, and one at place 2, at the upper left. A broken orange line goes through each chair and the middle: sigma 1 and sigma 2. An arrow leads from the first chair to the second. In the middle and on the right the model as one sees it from each chair. The two views are the same, with one hydrogen atom in front and an orange line through it, once called sigma 1 and once sigma 2.")
def walk(c):
    page(c, FULL, 2.3)
    at = (2.75, 2.95)
    c.circle(at, 1.5, color=DARK, fill=PAPER, width=1.1)
    for k in (0, 1):
        a = PLACE[k]
        c.segment(polar(1.62, a, at), polar(1.8, a + 180, at), color=MIRROR, width=1.2, dash="dashed")
        c.label(polar(2.08, a + 180, at), rf"\sigma_{k + 1}", pos="center", color=MIRROR, size="small")
        corners = [(1.68, -0.3), (2.12, -0.3), (2.12, 0.3), (1.68, 0.3)]
        turned = [(at[0] + x * math.cos(math.radians(a)) - y * math.sin(math.radians(a)), at[1] + x * math.sin(math.radians(a)) + y * math.cos(math.radians(a))) for x, y in corners]
        c.path(turned, closed=True, color=DARK, fill=SHADE, width=1.1)
        c.text(polar(1.9, a, at), str(k + 1), size="small", tick=True)
    hydrogen(c, at, 0.85)
    c.path([polar(2.42, a, at) for a in np.linspace(12, 106, 30)], color="ink", width=1.2, arrow="->")
    mol = molecules.structure("structures/ammonia.yaml")
    xyz = [(0, 0, 0)] + [(0.9377 * math.cos(math.radians(a)), -0.3816, -0.9377 * math.sin(math.radians(a))) for a in PLACE]
    seen = []
    for k in (0, 1):
        spot = (7.35 + 3.95 * k, 3.05)
        way = max(range(0, 360, 5), key=lambda t: _spot(xyz[1 + k], t, TILT, SCALE, spot)[1])
        balls = np.array([_spot(p, way, TILT, SCALE, (0, 0))[0] for p in xyz])
        seen.append(balls[np.lexsort(balls.round(4).T)])
        assert abs(_spot(xyz[1 + k], way, TILT, SCALE, (0, 0))[0][0]) < 1e-6
        c.segment((spot[0], 4.95), (spot[0], 1.35), color=MIRROR, width=1.4, dash="dashed")
        c.label((spot[0], 5.25), rf"\sigma_{k + 1}", pos="center", color=MIRROR)
        models.molecule(c, mol, way, TILT, scale=SCALE, at=spot, xyz=xyz)
        c.text((spot[0], 0.55), f"from chair {k + 1}", tick=True)
    assert np.allclose(*seen, atol=1e-6)
