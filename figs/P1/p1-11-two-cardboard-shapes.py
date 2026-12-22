"""P1, Chapter 11, fig:sha-two-cardboard-shapes. Two tetrahedra with four colours at the corners, one the mirror image of the other,
after the models of cardboard that van 't Hoff asks his reader to make (vanthoff1891, page 24)."""

import numpy as np

from chb.figlib import WIDE, figure, models, tint

RED, BLUE = "#C0392B", "#1F5FA8"
COLOUR = {"black": "#1A1A1A", "red": RED, "blue": BLUE, "white": "white"}
R = 1.3
BASE = [np.array([R * 2 * np.sqrt(2) / 3 * np.sin(t), -R / 3, R * 2 * np.sqrt(2) / 3 * np.cos(t)]) for t in np.radians([0, 120, 240])]
CORNERS = [np.array([0, R, 0]), *BASE]                      # one corner on top, one of the three below in front
LEFT = dict(zip(("black", "white", "red", "blue"), CORNERS, strict=True))
RIGHT = {k: v * np.array([-1, 1, 1]) for k, v in LEFT.items()}      # the image in a mirror that stands between them
FACES = [("black", "white", "red"), ("black", "red", "blue"), ("black", "blue", "white"), ("white", "red", "blue")]


def hand(shape):
    """+1 or -1: the way round red, blue, white as black sees them. A turn cannot change it."""
    m = np.array([shape[k] - shape["black"] for k in ("white", "red", "blue")])
    return int(np.sign(np.linalg.det(m)))


def edges(shape):
    return {round(float(np.linalg.norm(shape[p] - shape[q])), 9) for p in shape for q in shape if p < q}


assert hand(LEFT) == -hand(RIGHT) and len(edges(LEFT)) == len(edges(RIGHT)) == 1
# With a second white corner in place of the black one, a mirror image is the same shape: exchanging two equal corners changes the hand.
assert hand({**RIGHT, "black": RIGHT["white"], "white": RIGHT["black"]}) == hand(LEFT)


def solid(c, shape, at):
    view = {"turn": 0, "tilt": 14, "at": at, "scale": 1.0}
    flat = {k: models._place(v, **view)[0] for k, v in shape.items()}
    seen = set()
    for f in FACES:
        n = np.cross(shape[f[1]] - shape[f[0]], shape[f[2]] - shape[f[0]])
        n = n if n @ sum(shape[k] for k in f) > 0 else -n
        if models.view(n, 0, 14)[2] > 0:
            c.polygon([flat[k] for k in f], fill=tint("#B98B55", 0.62 if "red" in f else 0.78), color="none", width=0)
            seen |= {frozenset(p) for p in ((f[0], f[1]), (f[1], f[2]), (f[0], f[2]))}
    names = list(shape)
    for i, p in enumerate(names):
        for q in names[:i]:
            back = frozenset((p, q)) not in seen
            c.segment(flat[p], flat[q], width=0.7 if back else 1.2, dash="dashed" if back else None, color="muted" if back else "ink")
    for k, p in flat.items():
        c.circle(p, 0.2, n=40, fill=COLOUR[k], color="ink", width=1.0, layer=3)
    return flat


@figure("p1-11-two-cardboard-shapes", size=(WIDE, 2.35), kind="drawing",
        alt="Two tetrahedra of cardboard with a dashed mirror line between them. Both have a black corner on top and a white corner in front. "
            "In the left one the red corner is at the right and the blue one at the left. In the right one red is at the left and blue at the right.")
def two_shapes(c):
    c.fixed = 1.0
    for shape, x in ((LEFT, -2.2), (RIGHT, 2.2)):
        flat = solid(c, shape, (x, 0))
        for k, p in flat.items():
            side = "above" if k == "black" else "below" if k == "white" else "right" if p[0] > x else "left"
            c.text(p, k, pos=side, gap=8)
    c.segment((0, -1.4), (0, 1.75), width=0.9, dash="dashed", color="muted")
    c.text((0, -1.45), "mirror", pos="below", color="mutedtext")
