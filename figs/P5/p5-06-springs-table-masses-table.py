"""P5, Chapter 6, fig:nmd-tables. The table of springs and the table of masses of carbon dioxide along its row."""

from _p5 import page, tint
from _p5_06 import row

from chb.figlib import figure

K, B = 1551, 133
TABLE = [[K, B - K, -B], [B - K, 2 * K - 2 * B, B - K], [-B, B - K, K]]
assert all(sum(r) == 0 for r in TABLE)
WORDS = [["$k$", "$-k+k_{12}$", "$-k_{12}$"], ["$-k+k_{12}$", "$2k-2k_{12}$", "$-k+k_{12}$"], ["$-k_{12}$", "$-k+k_{12}$", "$k$"]]


def sign(n):
    return str(n) if n >= 0 else f"$-${-n}"


@figure("p5-06-springs-table-masses-table", size=(5.3, 2.75), kind="drawing",
        alt="On top, carbon dioxide with the ways u1, u2 and u3 of its atoms and the springs k of its two bonds. Below on the left, the table of springs with three rows and three columns: 1551, minus 1418, minus 133; minus 1418, 2836, minus 1418; minus 133, minus 1418, 1551 newtons per metre. "
            "Below on the right, the table of masses with 15.995, 12.000 and 15.995 on the diagonal and zeros elsewhere.")
def tables(c):
    page(c, 5.3, 2.75)
    spots = row(c, 6.73, 6.0, size=2.0)
    for n, (x, y) in enumerate(spots):
        c.arrow((x, y + 0.45), (x + 0.7, y + 0.45), width=1.2)
        c.text((x + 0.8, y + 0.47), rf"$u_{n + 1}$", pos="right", gap=0)
    for n in (0, 1):
        c.text((spots[n][0] + 1.0, 5.75), "$k$", pos="below", gap=1)
    wide, high = 2.05, 0.95
    x0, top = 1.3, 4.2
    for i in range(3):
        c.text((x0 + (i + 0.5) * wide, top + 0.24), rf"\strut $u_{i + 1}$", size="small", color="mutedtext")
        c.text((x0 - 0.12, top - (i + 0.5) * high), rf"\strut atom {i + 1}", pos="left", size="small", color="mutedtext", gap=0)
        for j in range(3):
            x, y = x0 + j * wide, top - i * high
            c.polygon([(x, y), (x + wide, y), (x + wide, y - high), (x, y - high)], fill=tint("accent", 0.8 if i == j else 0.94), color="light", width=0.7)
            c.text((x + wide / 2, y - 0.3), r"\strut " + WORDS[i][j])
            c.text((x + wide / 2, y - 0.7), r"\strut " + sign(TABLE[i][j]), size="small", color="mutedtext")
    c.text((x0 + 1.5 * wide, 0.65), r"\strut table of springs $\mathbf F$, in N/m", size="small")
    x1, w = 8.6, 1.4
    for i in range(3):
        for j in range(3):
            x, y = x1 + j * w, top - i * high
            c.polygon([(x, y), (x + w, y), (x + w, y - high), (x, y - high)], fill=tint("accent", 0.8 if i == j else 0.97), color="light", width=0.7)
            c.text((x + w / 2, y - high / 2), r"\strut " + (("15.995", "12.000", "15.995")[i] if i == j else "0"), color="ink" if i == j else "muted")
    c.text((x1 + 1.5 * w, 0.65), r"\strut table of masses $\mathbf M$, in u", size="small")
