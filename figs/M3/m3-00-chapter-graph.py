"""M3, How to use this book, fig:m3-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _m3_00 import (
    CERAMIC,
    FULL,
    PARTS,
    PATHS,
    PULL,
    RIGHT,
    STRUT,
    TITLES,
    USES,
    WRONG,
    figure,
)

ROW, SPACE = 0.43, 0.06
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= SPACE
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((7.9, PULL, "the whole", "book"), (9.5, RIGHT, "what", "carries"), (11.1, CERAMIC, "what", "answers"), (12.7, WRONG, "making", "and living"))
SAY = ", ".join(f"{u} to {n}" for n, before in USES.items() for u in before)
WAYS = "; ".join(f"{one} {two}, with {', '.join(map(str, sorted(path)))}" for (_, _, one, two), (_, path) in zip(COLS[1:], PATHS[1:], strict=True))


@figure("m3-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt=f"A list of the fourteen chapters in five parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: {SAY}. "
            f"Four columns on the right mark four ways: the whole book; {WAYS}.")
def views(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.1 * (n - u) + 0.05 if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.9)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
    for (x, ink, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.62), STRUT + one, size="small", color=ink)
        c.text((x, 0.2), STRUT + two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in path:
            c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.15, 13.5, y + 0.2, 0.95)
