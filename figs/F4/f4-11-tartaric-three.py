"""F4, Chapter 11, fig:han-tartaric. Four crosses of tartaric acid, and only three substances."""

import numpy as np
from _f4_06 import cross, ladder
from _f4_11 import BAD, GOOD, letter, note, page

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
CHAIN = (2, 4, 6, 8)
FOUR = (("structures/tartaric-acid-2r3r.yaml", ["right", "left"], "RR"), ("structures/tartaric-acid-2s3s.yaml", ["left", "right"], "SS"),
        ("structures/tartaric-acid-meso.yaml", ["right", "right"], "RS"))


@figure("f4-11-tartaric-three", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Four crosses with COOH above and below. First OH right then left, R and R. Second OH left then right, S and S. Third both OH right, "
            "R and S. Fourth both OH left, S and R. A dashed line runs through the middle of the last two, and an arrow says that half a turn on "
            "the paper leads from one to the other.")
def tartaric_three(c):
    page(c, FULL, 2.55)
    xs, y, step = (1.6, 4.85, 8.55, 11.85), 4.05, 1.1
    rows = []
    for path, want, letters in FOUR:
        mol = molecules.structure(path)
        way = ladder(path, CHAIN)
        got = letter(mol, 4) + letter(mol, 6)
        if way != want:                                     # the record may begin at the other end of a chain with equal ends
            way, got = [{"right": "left", "left": "right"}[w] for w in reversed(way)], got[::-1]
        assert way == want and got == letters, (path, way, got)
        rows.append((way, letters))
    rows.append((["left", "left"], "SR"))                   # the third after half a turn: upside down, and left for right
    third = rows[2][0]
    assert [{"right": "left", "left": "right"}[w] for w in reversed(third)] == rows[3][0]
    for x, (way, letters) in zip(xs, rows):
        cross(c, (x, y), [("H", "OH") if w == "right" else ("OH", "H") for w in way], "COOH", "COOH", arm=0.78, step=step, end=0.8)
        for k, s in enumerate(letters):
            q = (x + 0.24, y - k * step + 0.24)
            c.text(q, rf"\emph{{{s}}}", color=GOOD if s == "R" else BAD)
        note(c, (x, 1.35), rf"(2\emph{{{letters[0]}}},3\emph{{{letters[1]}}})", "ink")
    for x in xs[2:]:
        c.segment((x - 1.35, y - step / 2), (x + 1.35, y - step / 2), color="accent", width=1.2, dash="dashed")
    note(c, ((xs[0] + xs[1]) / 2, 0.55), "mirror images, two substances")
    note(c, ((xs[2] + xs[3]) / 2, 0.55), "one substance, drawn twice")
    m, r = (xs[2] + xs[3]) / 2, 0.75
    t = np.radians(np.linspace(140, 45, 30))
    pts = [(m + r * np.cos(a), 5.05 + r * np.sin(a)) for a in t]
    c.path(pts[:-2], color="mutedtext", width=1.1)
    c.arrow(tuple(pts[-4]), tuple(pts[-1]), color="mutedtext", width=1.1)
    c.text((m, 5.2), "half a turn", color="mutedtext", size="small")
