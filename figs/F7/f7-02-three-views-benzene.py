"""F7, Chapter 2, fig:knd-three-views. Benzene: a closed bottle, the ring of the molecule, and its 24 moves in one line."""

from _f7 import colour, move, page
from _f7_02 import read, show

from chb.figlib import FULL, figure, photo

MOVES = [("E", 1), ("C6", 2), ("C3", 2), ("C2", 1), ("C2'", 3), ("C2''", 3), ("i", 1), ("S3", 2), ("S6", 2), ("sh", 1), ("sd", 3), ("sv", 3)]


@figure("f7-02-three-views-benzene", size=(FULL, 2.4), kind="three-views",
        alt="Three views of benzene. What you see: a photograph of a closed bottle of benzene with a label. What the particles do: a flat ring of six carbon atoms, each with one hydrogen atom, with an upright axis of order 6. What the symbols say: twelve classes of moves, together 24.")
def views(c):
    page(c, FULL, 2.4)
    assert sum(n for _, n in MOVES) == 24
    for x, words in ((2.0, "what you see"), (6.5, "what the particles do"), (11.2, "what the symbols say")):
        c.text((x, 5.75), words)
    p = photo.read("photos/benzene-bottle")
    w = min(3.6, 5.0 * p.width / p.height)
    photo.show(c, p, width=w, at=(2.0 - w / 2, 5.3), bar=False, credit=False)
    show(c, read("benzene"), (12, 28, 0.62, (6.5, 2.75)), [("a", (0, 1, 0), 6, 2.6)])
    for k, (kind, n) in enumerate(MOVES):
        c.label((9.6 + 1.05 * (k % 4), 4.35 - 0.85 * (k // 4)), move(kind, n), pos="center", color=colour(kind))
    c.segment((9.2, 1.95), (13.1, 1.95), color="muted", width=0.9)
    c.label((11.2, 1.4), r"24\;\text{moves:}\;\;\mathrm{D_{6h}}", pos="center")
