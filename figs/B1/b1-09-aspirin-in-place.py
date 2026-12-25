"""B1, Chapter 9, fig:inh-aspirin. Serine 530 with its acetyl group and the side chains around it, from the crystal 5F19 (data/B1/two-medicines). The still of
interactive/aspirin-in-place."""

import math

import numpy as np
from _b1 import page
from _b1_08 import say
from _b1_09 import BRAKE, crystal, view
from chb.figlib import FULL, figure

ROWS = ((-0.784, -0.003, -0.62), (0.13, -0.978, -0.16), (-0.606, -0.206, 0.768))
SCALE = 0.56                                              # cm for 1 Å


@figure("b1-09-aspirin-in-place", size=(FULL, 3.1), kind="molecule-3d",
        alt="Side chains as sticks around a serine. Its oxygen, red, carries a small orange group of two carbons with a red oxygen. A dashed line of 0.31 nanometres leads from this oxygen to the OH group of tyrosine 385. Around it lie two phenylalanines, two valines and a second tyrosine.")
def draw(c):
    page(c, FULL, 3.1)
    all_ = view("serine-530", ROWS, ("OAS", ("C1A",)), ("OAS",))
    place = {(a[1], a[2]): (6.8 + SCALE * a[4], 2.75 + SCALE * a[5], SCALE * a[6]) for a in all_}
    parts = []
    for n in sorted({a[1] for a in all_}):
        for orange in (False, True):
            group = [a for a in all_ if a[1] == n and (n == 530 and a[2] in ("C1A", "C2A", "OAC") or not orange) and (orange or a[2] not in ("C2A", "OAC"))]
            if orange and n != 530 or not group:
                continue
            parts.append(([place[n, a[2]] for a in group], [(a[3], np.array(a[4:])) for a in group], BRAKE if orange else "#6B7280", 3.4 if orange else 2.6))
    far = math.dist(next(a[4:] for a in all_ if a[1:3] == (385, "OH")), next(a[4:] for a in all_ if a[1:3] == (530, "OAC")))
    assert round(far, 1) == 3.1
    crystal(c, parts, [(place[385, "OH"], place[530, "OAC"], "ink")])
    for n, words, dx, dy in ((530, "serine 530", -0.6, -0.5), (385, "tyrosine 385", -1.25, 0.65), (348, "tyrosine 348", -4.0, 0.7), (344, "valine 344", 0.3, 0), (349, "valine 349", 0.2, 0), (205, "phenylalanine 205", 1.4, -0.9),
                             (381, "phenylalanine 381", -0.6, -0.5)):
        p = place[n, "CB"]
        say(c, (p[0] + dx, p[1] + dy), words, "right", "mutedtext")
