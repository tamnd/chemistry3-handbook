"""I2, Chapter 3, fig:cis-fifteen. All fifteen ways to mark two corners of an octahedron."""

from itertools import combinations

from _i2_03 import ACROSS, forms, mini, page, panel

from chb.figlib import FULL, figure


@figure("i2-03-fifteen-pairs", size=(FULL, 3.15), aspect="auto", kind="structure",
        alt="Fifteen small octahedra, each with two marked corners. In twelve of them the two marks are neighbours. The last three stand in a box of "
            "their own, and their marks are across from each other: left and right in two ways, and above and below.")
def fifteen_pairs(c):
    page(c, FULL, 3.15)
    pairs = list(combinations(range(6), 2))
    bent, straight = [p for p in pairs if ACROSS[p[0]] != p[1]], [p for p in pairs if ACROSS[p[0]] == p[1]]
    assert (len(bent), len(straight)) == (12, 3) and sorted(n for _, n, _ in forms("MA4B2", "octahedron")[0]) == [3, 12]
    panel(c, 5.42, 0.06, 13.3, 2.95)
    for k, pair in enumerate(bent + straight):
        x, y = 1.45 + 2.64 * (k % 5), 6.9 - 2.5 * (k // 5)
        mini(c, x, y, ["B" if i in pair else "A" for i in range(6)], s=0.82, r=0.19)
    c.text((2.77, 0.4), r"\strut a right angle: 12 drawings, one form", gap=0, color="mutedtext")
    c.text((9.36, 0.4), r"\strut straight: 3 drawings, one form", gap=0, color="mutedtext")
