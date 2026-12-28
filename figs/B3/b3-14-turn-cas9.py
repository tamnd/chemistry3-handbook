"""B3, Chapter 14, fig:cpr-turn. Cas9 with its guide and the target strand, from the entry 4OO8 (_b3_14_cas9.py): all of it on the left, the strands and the part that cuts on the right. The moving figure is interactive/turn-cas9."""

import itertools
import math

from _b3 import DNA, RNA, page
from _b3_01 import words
from _b3_14_cas9 import BLADE, BOND, CUTS, GUIDE, HOLD, PAIRS, REST, SITE, TARGET, pieces, places
from chb.figlib import FULL, figure

DARK, LIGHT, SWING = "#0F6868", "#86C5C5", "#B45309"


def look(turn, tilt, scale, x, y):
    a, b = math.radians(turn), math.radians(tilt)

    def at(p):
        u, v, w = p
        u, w = u * math.cos(a) + w * math.sin(a), w * math.cos(a) - u * math.sin(a)
        return x + scale * u, y + scale * (v * math.cos(b) - w * math.sin(b)), v * math.sin(b) + w * math.cos(b)
    return at


@figure("b3-14-turn-cas9", size=(FULL, 3.3), aspect="auto", kind="molecule-3d",
        alt="On the left a protein as winding bands, the upper half dark teal and the lower half light teal. In the groove between the halves lies a short helix of a pink and a blue strand, and the pink strand goes on through the protein to the right and down. On the right the same without most of the protein: the helix of twenty pairs, the long pink tail with its folds, and a small orange part of the protein; a dashed line of 3.2 nanometres goes from this part to a bond of the blue strand.")
def turn_cas9(c):
    page(c, FULL, 3.3)
    if not 32 < math.dist(SITE, BOND) < 32.3:
        raise ValueError("the working place is not 3.2 nanometres away from its bond")
    for x, full in ((3.35, True), (9.85, False)):
        at, parts = look(15, 12, 0.0545, x, 4.65), []

        def piece(pts, ink, wide, edge=1.3, parts=parts, at=at):
            q = [at(p) for p in pts]
            parts.append((sum(p[2] for p in q) / len(q), q, ink, wide, edge))
        for text, ink in ((HOLD, DARK), (CUTS, LIGHT), (BLADE, LIGHT if full else SWING)):
            if full or text == BLADE:
                for run in pieces(text):
                    for k in range(0, len(run) - 1, 2):
                        piece(run[k:k + 3], ink, 1.7, 0.9)
        for text, ink in ((GUIDE, RNA), (REST, RNA), (TARGET, DNA)):
            for a, b in itertools.pairwise(places(text)):
                piece((a, b), ink, 3.2)
        for p in places(PAIRS):
            piece((p[:3], p[3:]), "#94A3B8", 1.6, 0.8)
        for _, q, ink, wide, edge in sorted(parts, key=lambda p: p[0]):
            c.path([p[:2] for p in q], color="white", width=wide + edge)
            c.path([p[:2] for p in q], color=ink, width=wide)
        if not full:
            a, b = at(SITE)[:2], at(BOND)[:2]
            c.segment(a, b, color="#BE123C", width=1.3, dash="dashed")
            for p in (a, b):
                c.circle(p, 0.09, fill="#BE123C", color=None)
            words(c, 7.2, 1.15, "3.2 nm from the working place", "right", "#BE123C")
            words(c, 7.2, 0.7, "to the bond that it cuts", "right", "#BE123C")
    c.segment((0.3, 0.85), (0.3 + 50 * 0.0545, 0.85), width=1.2)
    words(c, 0.3, 0.45, "5 nm", "right")
    for k, (ink, t) in enumerate(((RNA, "the RNA"), (DNA, "one strand of the target"))):
        c.circle((0.35, 8.05 - 0.45 * k), 0.12, fill=ink, color=None)
        words(c, 0.6, 8.05 - 0.45 * k, t, "right")
    for k, (ink, t) in enumerate(((DARK, "half that holds the guide"), (LIGHT, "half that cuts"))):
        c.circle((5.0, 8.05 - 0.45 * k), 0.12, fill=ink, color=None)
        words(c, 5.25, 8.05 - 0.45 * k, t, "right")
    c.circle((10.0, 8.05), 0.12, fill=SWING, color=None)
    words(c, 10.25, 8.05, "part that swings", "right")
