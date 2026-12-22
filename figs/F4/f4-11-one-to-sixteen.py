"""F4, Chapter 11, fig:han-doubling. A tree that doubles at each centre: 1, 2, 4, 8 and 16 forms."""

from _f4_11 import PLACE, note, page

from chb.figlib import FULL, figure

COLOURS = "real"
INK = {"R": PLACE[2], "S": PLACE[1]}


@figure("f4-11-one-to-sixteen", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A tree that grows from left to right. At each of four centres every branch splits into R and S, so there are 2, 4, 8 and at last 16 "
            "ends. Examples stand above: carvone with one centre, tartaric acid with two, menthol with three, glucose with four.")
def one_to_sixteen(c):
    page(c, FULL, 2.75)
    xs, top, low = [0.6, 3.3, 6.0, 8.7, 11.4], 5.05, 0.35
    level = {0: [((top + low) / 2, "")]}
    for n in range(1, 5):
        gap = (top - low) / 2 ** n
        level[n] = [(top - gap * (k + 0.5), level[n - 1][k // 2][1] + "RS"[k % 2]) for k in range(2 ** n)]
        for k, (y, word) in enumerate(level[n]):
            c.path([(xs[n - 1] + (0.18 if n > 1 else 0), level[n - 1][k // 2][0]), (xs[n - 1] + 1.0, y), (xs[n] - 0.18, y)],
                   color=INK[word[-1]], width=1.1)
            c.text((xs[n], y), rf"\emph{{{word[-1]}}}", color=INK[word[-1]], size="small" if n < 4 else "scriptsize")
    c.circle((xs[0], (top + low) / 2), 0.07, n=20, fill="ink", color="ink")
    words = {w for _, w in level[4]}
    assert len(words) == 16 and all(len({w for _, w in level[n]}) == 2 ** n for n in level)
    for n, name in ((1, "one centre"), (2, "two"), (3, "three"), (4, "four")):
        note(c, (xs[n], 6.55), name)
        c.text((xs[n], 5.95), rf"\textbf{{{2 ** n}}}", size="large")
    y, word = level[4][4]
    c.text((xs[4] + 0.35, y), rf"\emph{{{word}}}", pos="right", color="mutedtext", size="small")
