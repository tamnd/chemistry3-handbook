"""O3, Chapter 3: ring with an oxygen."""

from _o3_03_draw import FULL, page, bond_letters, drop, EMPTY_INK, FULL_INK, np, words, figure


@figure("o3-03-ring-with-an-oxygen", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Two chairs of a ring with one oxygen atom. Left, the OH group stands upright at the carbon atom beside the "
            "oxygen, pointing down, and the upright lone pair of the ring oxygen points up, opposite to it. Right, the OH "
            "group points to the side, and the lone pair has no C-O bond opposite.")
def ring_with_an_oxygen(c):
    page(c, FULL, 2.5)
    ring = [(1.8, -0.3), (0.9, 0.35), (-0.7, 0.1), (-1.8, 0.35), (-0.9, -0.35), (0.7, -0.1)]
    for x, upright, name in ((3.1, True, "upright OH: anti to the lone pair"), (9.9, False, "OH at the rim: not anti")):
        p = [np.array([x + 1.05 * u, 3.35 + 1.35 * v]) for u, v in ring]
        for k in range(6):
            c.segment(p[k], p[(k + 1) % 6], color="ink", width=1.6)
        drop(c, p[1], 0, 1.35, 0.38, FULL_INK)
        down, side = p[0] + np.array([0, -1.15]), p[0] + np.array([1.0, 0.22])
        for q, text, ink in ((down, "OH" if upright else "H", upright), (side, "H" if upright else "OH", not upright)):
            c.segment(p[0], q, color=EMPTY_INK if ink else "ink", width=2.4 if ink else 1.3)
            bond_letters(c, q + (np.array([0.08 if len(text) > 1 else 0, 0])), text, 0.27, EMPTY_INK if ink else "ink")
        bond_letters(c, p[1], "O", 0.23)
        words(c, x + 0.3, 0.45, name)
    words(c, 4.45, 5.0, "lone pair", FULL_INK, pos="right")
