"""P5, How to use this book, fig:p5-chapter-graph. The fourteen chapters, what each one uses, and four ways through them
(docs/plan/volumes/P5.md, Section 3.1)."""

import math
import re
from pathlib import Path

from _p5 import GREY, JUMP, SHAKE, STRUT, TURN

from chb.figlib import FULL, figure

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P5-molecular-spectroscopy"
PARTS = [("I  One bond and its lines", range(1, 6)), ("II  Many atoms and many electrons", range(6, 12)), ("III  Machines, sky and the unknown", range(12, 15))]
TITLES = {n: re.search(r"^title: (.*)$", (next(CONTENT.glob(f"{n:02d}-*/index.md"))).read_text(encoding="utf-8"), re.MULTILINE)[1].strip('"') for n in range(1, 15)}
USES = {2: (1,), 3: (2,), 4: (2,), 5: (3, 4), 6: (4,), 7: (3, 6), 8: (2, 4), 9: (8,), 10: (5,), 11: (8,), 12: (10,), 13: (3, 6, 10), 14: (5, 6, 7, 12)}
PATHS = [("the whole", "book", GREY, set(range(1, 15)), set()), ("infrared", "at work", SHAKE, {1, 2, 4, 5, 6, 7, 10, 12, 14}, {3}),
         ("air", "and sky", TURN, {1, 3, 4, 5, 6, 10, 13}, {2}), ("colour and", "electrons", JUMP, {1, 2, 4, 8, 9, 11}, set())]
for *_, way, lent in PATHS:                                      # what a way borrows from a chapter that it leaves out; the text says so
    assert set().union(*(USES.get(n, ()) for n in way)) - way == lent, way
ROW, GAP = 0.47, 0.1
Y, HEAD, y = {}, {}, 0.0
for part, chapters in PARTS:
    y -= GAP
    HEAD[part] = y
    y -= ROW
    for m in chapters:
        Y[m] = y
        y -= ROW


@figure("p5-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2; 2 to 3, 4 and 8; 3 to 5, 7 and 13; 4 to 5, 6 and 8; 5 to 10 and 14; 6 to 7, 13 and 14; 7 to 14; 8 to 9 and 11; 10 to 12 and 13; 12 to 14. "
            "Four columns on the right mark four ways: the whole book; infrared at work with Chapters 1, 2, 4, 5, 6, 7, 10, 12 and 14; air and sky with 1, 3, 4, 5, 6, 10 and 13; colour and electrons with 1, 2, 4, 8, 9 and 11.")
def chapters_(c):
    for part, _ in PARTS:
        c.text((0.4, HEAD[part]), STRUT + part, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.125 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
    for x, (one, two, ink, way, _) in zip((7.6, 9.1, 10.6, 12.2), PATHS, strict=True):
        c.text((x, 0.66), STRUT + one, size="small", color=ink)
        c.text((x, 0.22), STRUT + two, size="small", color=ink)
        last = sorted(way)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in way:
            c.circle((x, Y[n]), 0.2, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.5, 13.3, y + 0.2, 1.0)
