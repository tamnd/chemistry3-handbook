"""S13, Chapter 10, fig:tre-tug-meter. The three questions for two atoms, side by side: the still picture for Na and Cl."""

from _s13 import ELECTRON, PROTON, page
from _s13_10 import CLOUD, RADIUS, Z, counts, disc, inner

from chb.figlib import FULL, figure, tint


@figure("s13-10-tug-meter", size=(FULL, 2.7), kind="drawing",
        alt="Three rows of bars for sodium and chlorine. Plus in the nucleus: 11 and 17. Shells: 3 and 3. Electrons between: 10 and 10. What comes through: plus 1 and plus "
            "7. On the right the two atoms to one scale: sodium is larger.")
def tug(c):
    page(c, FULL, 2.7)
    names = ("Na", "Cl")
    rows = (("1. plus in the nucleus", [Z[s] for s in names], PROTON, 20), ("2. shells", [len(counts(Z[s])) for s in names], "#475569", 4),
            ("3. electrons between", [inner(Z[s]) for s in names], ELECTRON, 20), ("comes through", [Z[s] - inner(Z[s]) for s in names], PROTON, 20))
    assert [r[1] for r in rows] == [[11, 17], [3, 3], [10, 10], [1, 7]]
    for i, (words, values, colour, top) in enumerate(rows):
        y = 5.75 - 1.55 * i
        c.text((4.1, y), words, pos="left")
        for j, (s, v) in enumerate(zip(names, values, strict=True)):
            yy = y + 0.28 - 0.56 * j
            c.label((4.5, yy), rf"\mathrm{{{s}}}", pos="center", size="footnotesize")
            c.polygon([(4.85, yy - 0.18), (4.85 + 3.6 * v / top, yy - 0.18), (4.85 + 3.6 * v / top, yy + 0.18), (4.85, yy + 0.18)],
                      fill=tint(colour, 0.45), color=colour, width=0.6)
            c.label((4.85 + 3.6 * v / top, yy), str(v), pos="right", size="footnotesize")
    for s, y in zip(names, (4.75, 1.7), strict=True):
        disc(c, 11.4, y, RADIUS[s] * 0.0092, rf"\mathrm{{{s}}}", rf"{RADIUS[s]}\ \mathrm{{pm}}", colour=CLOUD)
