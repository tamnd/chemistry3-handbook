"""P10, How to use this book, fig:p10-chapter-graph. The fourteen chapters, what each one needs, and four ways through them."""

from _p10_00 import ALPHA, BETA, DAUGHTER, FULL, GREY, INK, MOTHER, PARTS, PATHS, TITLES, USES, figure, tint, words

ROW, SPACE = 0.43, 0.06
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= SPACE
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((8.35, INK, "the whole", "book"), (9.75, MOTHER, "clocks", ""), (11.35, DAUGHTER, "in the", "news"), (13.0, BETA, "chemistry", "with traces"))
SAY = "; ".join(f"{n} needs {', '.join(map(str, before))}" for n, before in USES.items())
WAYS = "; ".join(f"{one} {two}, with {', '.join(map(str, sorted(path)))}" for (_, _, one, two), (_, path) in zip(COLS[1:], PATHS[1:], strict=True))


@figure("p10-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt=f"A list of the fourteen chapters in four parts. A column says what each one needs: {SAY}. Four columns on the right mark four ways: the whole book; {WAYS}.")
def views(c):
    for title, _ in PARTS:
        words(c, 0.0, HEAD[title], title, pos="right", size="small", color=ALPHA)
    words(c, 6.6, 0.41, "needs", color=GREY, size="small")
    for k, (n, name) in enumerate(TITLES.items()):
        if k % 2 == 0:
            c.polygon([(-0.05, Y[n] - ROW / 2), (13.6, Y[n] - ROW / 2), (13.6, Y[n] + ROW / 2), (-0.05, Y[n] + ROW / 2)], fill=tint(GREY, 0.93), color=None)
        words(c, 0.55, Y[n], str(n), pos="left", size="small")
        words(c, 0.75, Y[n], name, pos="right", size="small")
        words(c, 6.6, Y[n], ", ".join(map(str, USES.get(n, ()))), size="small", color=GREY)
    for (x, ink, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        words(c, x, 0.62 if two else 0.41, one, size="small", color=ink)
        words(c, x, 0.2, two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in path:
            c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-0.1, 13.65, y + 0.2, 0.95)
