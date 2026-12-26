"""F7, Chapter 10, fig:cmb-d6h. The table of D6h from three rows, first with a sign for the half turn and then with one for the centre."""

from _f7_10 import DARK, HEAD, MIRROR, ROWS, TURN, M, group, page, row, square, tint

from chb.figlib import FULL, figure

THREE = ((1, 1, 1), (1, 1, -1), (2, -1, 0))
SIX = (("A1", "A2", "E2"), ("B1", "B2", "E1"))
ORDER = ("E", "C3", "C2'", "C2", "C6", "C2''", "i", "S6", "sd", "sh", "S3", "sv")


def grid(c, x, y, cell, rows, names, block, size):
    """Numbers in blocks: a block with the opposite sign is orange."""
    n, m = len(rows), len(rows[0])
    for i in range(0, n, block):
        for j in range(0, m, block):
            flip = rows[i][j] < 0
            square(c, (x + j * cell + 0.03, y - (i + block) * cell + 0.03), (x + (j + block) * cell - 0.03, y - i * cell - 0.03), color=None, fill=tint(MIRROR if flip else TURN, 0.8 if flip else 0.86))
    for i, line in enumerate(rows):
        c.label((x - 0.32, y - (i + 0.5) * cell), names[i], pos="center", size=size)
        for j, v in enumerate(line):
            c.text((x + (j + 0.5) * cell, y - (i + 0.5) * cell), str(v).replace("-", M), size=size)
    square(c, (x, y - n * cell), (x + m * cell, y), color=DARK, fill=None, width=0.8)


@figure("f7-10-d6h-from-smaller", size=(FULL, 2.75), kind="drawing",
        alt="Three square tables that grow. The first has three rows, those of D3. The second has six rows in four blocks: three blocks repeat the first table, and the one at the lower right has the opposite signs. The third has twelve rows, again in blocks. Between them stand two arrows, one for the half turn and one for the centre.")
def grow(c):
    page(c, FULL, 2.75)
    at = {name: k for k, (_, name) in enumerate(HEAD["D6h"])}
    names = [r + s for s in ("g", "u") for part in SIX for r in part]
    twelve = [[ROWS["D6h"][r][at[m]] for m in ORDER] for r in names]
    six = [[x for x in line[:6]] for line in twelve[:6]]
    assert tuple(tuple(line[:3]) for line in six[:3]) == THREE
    assert all(six[i + 3 * a][j + 3 * b] == THREE[i][j] * (-1) ** (a * b) for i in range(3) for j in range(3) for a in (0, 1) for b in (0, 1))
    assert all(twelve[i + 6 * a][j + 6 * b] == six[i][j] * (-1) ** (a * b) for i in range(6) for j in range(6) for a in (0, 1) for b in (0, 1))
    top = 5.75
    grid(c, 0.75, top, 0.5, THREE, [row(r) for r in ("A1", "A2", "E")], 3, "small")
    grid(c, 4.05, top, 0.47, six, [row(r) for part in SIX for r in part], 3, "small")
    grid(c, 8.65, top, 0.395, twelve, [row(r) for r in names], 3, "footnotesize")
    for x, g, n in ((1.5, "D3", "3 rows"), (5.45, "D6", "6 rows"), (11.0, "D6h", "12 rows")):
        c.label((x - 0.5, 6.25), group(g), pos="center")
        c.text((x + 0.45, 6.25), n, size="small")
    for x, y, what in ((2.35, 4.9, "$C_2$"), (6.95, 4.4, "$i$")):
        c.arrow((x + 0.05, y), (x + 0.9, y), color=TURN, width=1.6)
        c.text((x + 0.47, y + 0.32), what, size="small")
