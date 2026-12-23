"""Q1, Chapter 2, fig:box-chain-of-a-cyanine. The four chains with their electrons, and the box that reaches one bond farther on each side."""

from _q1_02 import DYES, FULL, GREY, INK, PLUS, SEEN, WALL, chain, math, page, text

from chb.figlib import figure

COLOURS = "real"
H = 2.75
B = 0.62                                                       # a bond in cm


@figure("q1-02-chain-of-a-cyanine", size=(FULL, H), kind="drawing",
        alt="Four rows. Each has a zigzag of carbon atoms between two nitrogen atoms in a pale cloud, and a bar under it, the box, that is one bond longer at each end: 6, 8, 10 and 12 bonds, that is 0.83, 1.11, "
            "1.39 and 1.67 nanometres. On the right the electrons are counted: 3 plus 3, 5 plus 3, 7 plus 3, 9 plus 3.")
def chains(c):
    page(c, FULL, H)
    dx = B * math.cos(math.radians(30))
    for i, (n, _) in enumerate(DYES):
        y = 5.85 - 1.5 * i
        chain(c, 4.6, y, n - 3, b=B, cloud=True)
        half = n * dx / 2
        c.segment((4.6 - half, y - 0.62), (4.6 + half, y - 0.62), color=WALL, width=1.0)
        for s in (-1, 1):
            c.segment((4.6 + s * half, y - 0.75), (4.6 + s * half, y + 0.42), color=WALL, width=2.0)
        c.circle((0.65, y), 0.2, n=50, color=GREY, fill=SEEN[i], width=0.6)
        text(c, 8.35, y + 0.18, f"{n - 3} C and 2 N: ${n - 3} + 3 = {n}$ electrons", INK, "right", gap=0)
        text(c, 8.35, y - 0.3, f"{n} bonds, {n * 0.139:.2f} nm", WALL, "right", gap=0)
    assert PLUS
