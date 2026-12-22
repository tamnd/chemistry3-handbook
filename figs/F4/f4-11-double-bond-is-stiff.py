"""F4, Chapter 11, fig:han-stiff. But-2-ene: one end of the double bond turns by 90 and by 180 degrees."""

import math

import numpy as np
from _f4_11 import BAD, GOOD, disc, note, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
A, B = math.radians(4), math.radians(28)                    # the eye stands a little above the plane


def flat(v):
    """The place on the page and the depth of a point in space."""
    x, y, z = v
    x, z = x * math.cos(A) + z * math.sin(A), -x * math.sin(A) + z * math.cos(A)
    return np.array([x, y * math.cos(B) - z * math.sin(B)]), y * math.sin(B) + z * math.cos(B)


def ahead(theta, v):
    """v turned about the bond, the x axis."""
    x, y, z = v
    return np.array([x, y * math.cos(theta) - z * math.sin(theta), y * math.sin(theta) + z * math.cos(theta)])


def scene(c, o, turn, size=1.12):
    o, parts = np.asarray(o, float), []
    t = np.linspace(0, 2 * math.pi, 40)
    for s, theta in ((-1, 0.0), (1, math.radians(turn))):
        core = np.array([s * 0.62, 0, 0])
        for up in (1, -1):                                   # above and below the plane, in one colour: the picture says nothing about the sign
            loop = [flat(core + ahead(theta, (0.25 * math.sin(a), up * 0.52 * (1 - math.cos(a)), 0))) for a in t]
            loop2 = [flat(core + ahead(theta, (0, up * 0.52 * (1 - math.cos(a)), 0.25 * math.sin(a)))) for a in t]
            wide = max((loop, loop2), key=lambda ps: np.ptp([p[0][0] for p in ps]))
            parts.append((np.mean([p[1] for p in wide]), "lobe", [o + size * p[0] for p in wide], "#7C8BD9"))
        for z, name in ((1, "CH3"), (-1, "H")):
            end = core + ahead(theta, (s * 0.55, 0, 0.95 * z))
            parts.append((flat(core)[1] / 2 + flat(end)[1] / 2, "line", core, end))
            parts.append((flat(end)[1], name, end, None))
        parts.append((flat(core)[1], "C", core, None))
    parts.append((0.0, "bond", np.array([-0.62, 0, 0]), np.array([0.62, 0, 0])))
    for _, kind, p, q in sorted(parts, key=lambda x: x[0]):
        if kind == "lobe":
            c.path(p, closed=True, fill=tint(q, 0.35), color=q, width=0.7)
        elif kind in ("line", "bond"):
            c.segment(o + size * flat(p)[0], o + size * flat(q)[0], width=2.2)
        elif kind == "C":
            disc(c, o + size * flat(p)[0], "C", r=0.19)
        elif kind == "H":
            disc(c, o + size * flat(p)[0], "H", r=0.19)
        else:
            c.circle(o + size * flat(p)[0], 0.31, n=40, fill="#3A3D42", color="ink", width=0.6)
            c.text(o + size * flat(p)[0], r"$\mathrm{CH_3}$", color="white")


@figure("f4-11-double-bond-is-stiff", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="But-2-ene three times. Left: the lobes above and below both carbon atoms stand side by side, and both CH3 groups are in front. "
            "Middle: the right end is turned by 90 degrees, its lobes lie flat, and they do not meet the lobes of the left end. Right: the "
            "right end is turned by 180 degrees, the lobes stand side by side again, and one CH3 group is in front and one behind.")
def stiff(c):
    page(c, FULL, 2.2)
    for x, turn, words, more, colour in ((2.25, 0, r"(\emph{Z})-but-2-ene", "two bonds", GOOD), (6.75, 90, "turned by 90°", "one bond", BAD),
                                         (11.25, 180, r"(\emph{E})-but-2-ene", "two bonds", GOOD)):
        scene(c, (x, 3.4), turn)
        note(c, (x, 0.95), words, "ink")
        note(c, (x, 0.45), more, colour)
    for x in (4.2, 8.7):
        c.arrow((x, 3.4), (x + 0.6, 3.4), color="muted", width=1.2)
