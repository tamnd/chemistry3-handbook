"""F2, Chapter 13, fig:was-signs. Three bottles that nobody should touch, seen from a distance."""

from _f2_01 import HOT, number
from _f2_13_store import SOLVENT, STEEL, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-three-signs", size=(FULL, 2.45), kind="drawing",
        alt="Three vessels on a board behind a red line. 1: a brown bottle with white crystals round its cap and on the floor of the liquid. 2: a can whose sides and top bulge outwards, so that it "
            "rocks. 3: a bottle whose label is stained and cannot be read. Below them: do not touch, leave together, call the person in charge.")
def signs(c):
    c.view(0, 13.4, 0, 5.35)
    c.polygon([(0.3, 1.75), (13.1, 1.75), (13.1, 1.9), (0.3, 1.9)], fill="#CDB68E", color=None)
    x, y, w, h = 2.3, 1.9, 1.7, 2.9
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.9), (x - w / 2, y + 0.9)], fill=tint(SOLVENT, 0.6), color=None)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.72 * h), (x + 0.3, y + 0.87 * h), (x + 0.3, y + 0.93 * h), (x - 0.3, y + 0.93 * h), (x - 0.3, y + 0.87 * h), (x - w / 2, y + 0.72 * h)], closed=True, width=1.2)
    c.rounded_rect(x - 0.42, y + 0.9 * h, x + 0.42, y + 1.03 * h, 0.04, fill=STEEL, color=None)
    c.rounded_rect(x - 0.72, y + 1.0, x + 0.72, y + 1.75, 0.04, fill="white", color=SOLVENT, width=0.9)
    words(c, x, y + 1.38, "ether")
    for u, v in ((-0.5, 2.66), (-0.36, 2.56), (-0.46, 2.52), (0.36, 2.56), (0.5, 2.64), (0.47, 2.52), (-0.6, 0.1), (-0.35, 0.09), (-0.1, 0.1), (0.2, 0.1), (0.5, 0.09), (0.05, 0.2), (-0.47, 0.22)):
        q, r = (x + u, y + v), 0.11
        c.polygon([(q[0] - r, q[1] - 0.5 * r), (q[0], q[1] - 0.9 * r), (q[0] + r, q[1] - 0.2 * r), (q[0] + 0.5 * r, q[1] + 0.9 * r), (q[0] - 0.6 * r, q[1] + 0.7 * r)], fill="white", color="ink", width=0.7)
    x = 6.7
    side = [(0.85, 0.12), (1.02, 0.6), (1.1, 1.15), (1.02, 1.7), (0.85, 2.2)]
    top = [(0.55, 2.38), (0.0, 2.46), (-0.55, 2.38)]
    base = [(-0.55, -0.0), (0.0, 0.0), (0.55, 0.0)]
    c.path([(x + u, y + v) for u, v in side + top + [(-u, v) for u, v in side[::-1]] + base], closed=True, fill=tint(STEEL, 0.6), color=STEEL, width=1.6)
    c.rounded_rect(x - 0.3, y + 2.44, x + 0.3, y + 2.75, 0.04, fill=STEEL, color=None)
    c.path([(x - 0.85, y + 0.0), (x - 0.85, y + 2.2)], color="muted", width=0.8, dash="dashed")
    c.path([(x + 0.85, y + 0.0), (x + 0.85, y + 2.2)], color="muted", width=0.8, dash="dashed")
    x = 11.1
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 1.3), (x - w / 2, y + 1.3)], fill=tint("#8A6D00", 0.7), color=None)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.72 * h), (x + 0.3, y + 0.87 * h), (x + 0.3, y + 0.93 * h), (x - 0.3, y + 0.93 * h), (x - 0.3, y + 0.87 * h), (x - w / 2, y + 0.72 * h)], closed=True, width=1.2)
    c.rounded_rect(x - 0.42, y + 0.9 * h, x + 0.42, y + 1.03 * h, 0.04, fill=STEEL, color=None)
    c.polygon([(x - 0.7, y + 0.55), (x + 0.68, y + 0.55), (x + 0.7, y + 1.75), (x + 0.2, y + 1.68), (x + 0.02, y + 1.8), (x - 0.7, y + 1.72)], fill="#EFE3C6", color="#9A7B3E", width=0.9)
    for v, a, b in ((1.42, -0.55, -0.2), (1.42, -0.05, 0.15), (1.1, -0.5, -0.38), (1.1, 0.1, 0.5), (0.8, -0.3, 0.05)):
        c.segment((x + a, y + v), (x + b, y + v), color=tint("ink", 0.62), width=1.6)
    for n, at, lines in ((1, 2.45, "crystals at the cap or in the liquid"), (2, 6.7, "sides that bulge"), (3, 11.1, "a label that nobody can read")):
        number(c, ((2.3, 6.7, 11.1)[n - 1] - 1.5, 4.7), n)
        words(c, at, 1.4, lines, size="footnotesize")
    c.segment((0.3, 1.0), (13.1, 1.0), color=HOT, width=2.4)
    words(c, 6.7, 0.5, "do not touch, leave together, call the person in charge", color=HOT, size="small")
