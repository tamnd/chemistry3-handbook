"""Shared by the figure of a problem of Chapter 6 of E1 and the figure of its solution: the bare ground of a scratch in stainless steel.

Atoms of the metal lie in rows. Four chromium atoms are at the surface of the scratch. The skin closes the surface at its left and right.
"""

from _e1_06 import CHROME, IRON, OXYGEN, atom, tint

R = 0.2
BARE = (3, 5, 6, 8)                 # the places of the chromium atoms in the upper row
INNER = {(1, 2), (1, 7), (2, 4), (2, 9), (3, 1), (3, 6)}


def ground(c, x, y, ions=False):
    """Twelve atoms in a row and four rows, the upper row at y. With ions=True the four chromium atoms have become ions of the new skin."""
    for j in range(4):
        for i in range(12):
            p = (x + 2 * R * i + R * (j % 2), y - 1.75 * R * j)
            chrome = (i in BARE) if j == 0 else (j, i) in INNER
            if j == 0 and i in BARE and ions:
                atom(c, p, 0.75 * R, CHROME)
                c.text(p, "+", pos="center", gap=0)
            else:
                atom(c, p, R, CHROME if chrome else IRON)


def old_skin(c, x, y):
    """The old skin at both ends: two ions of oxygen over a small ion of chromium."""
    for i in (0, 1, 10, 11):
        atom(c, (x + 2 * R * i, y + 1.8 * R), 0.95 * R, OXYGEN)
    for i in (0.5, 10.5):
        atom(c, (x + 2 * R * i, y + 0.95 * R), 0.4 * R, CHROME)


__all__ = ["BARE", "CHROME", "IRON", "OXYGEN", "R", "atom", "ground", "old_skin", "tint"]
