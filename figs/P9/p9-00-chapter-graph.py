"""P9, How to use this book, fig:p9-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

from _p9_00 import (
    BORROWED,
    DONE,
    FULL,
    GLOW,
    GREY,
    INK,
    PARTS,
    PATHS,
    STAR,
    TITLES,
    USES,
    figure,
    tint,
    words,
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
COLS = ((8.35, INK, "the whole", "book"), (9.95, GLOW, "light that", "comes back"), (11.55, DONE, "makes and", "breaks"), (13.0, STAR, "light", "outdoors"))
SAY = "; ".join(f"{n} uses {', '.join(map(str, before))}" for n, before in USES.items())
WAYS = "; ".join(f"{one} {two}, with {', '.join(map(str, sorted(path)))}" for (_, _, one, two), (_, path) in zip(COLS[1:], PATHS[1:], strict=True))


@figure("p9-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt=f"A list of the fourteen chapters in four parts. A column says what each one uses: {SAY}. Four columns on the right mark four ways: the whole book; {WAYS}. "
            "On the last way two small open circles stand for the borrowed Sections 7.2 and 8.4.")
def views(c):
    for title, _ in PARTS:
        words(c, 0.0, HEAD[title], title, pos="right", size="small", color="accent")
    words(c, 6.75, 0.41, "uses", color=GREY, size="small")
    for k, (n, name) in enumerate(TITLES.items()):
        if k % 2 == 0:
            c.polygon([(-0.05, Y[n] - ROW / 2), (13.6, Y[n] - ROW / 2), (13.6, Y[n] + ROW / 2), (-0.05, Y[n] + ROW / 2)], fill=tint(GREY, 0.93), color=None)
        words(c, 0.55, Y[n], str(n), pos="left", size="small")
        words(c, 0.75, Y[n], name, pos="right", size="small")
        words(c, 6.75, Y[n], ", ".join(map(str, USES.get(n, ()))), size="small", color=GREY)
    for (x, ink, one, two), (key, path) in zip(COLS, PATHS, strict=True):
        words(c, x, 0.62, one, size="small", color=ink)
        words(c, x, 0.2, two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in path:
            c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
        if key == "outdoors":
            for n, s in BORROWED.items():
                c.circle((x, Y[n]), 0.24, fill="white", color=ink, width=1.0)
                c.text((x, Y[n]), s, size="tiny", color=ink, gap=0)
    c.view(-0.1, 13.65, y + 0.2, 0.95)
