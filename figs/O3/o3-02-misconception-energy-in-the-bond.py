"""O3, Chapter 2: misconception energy in the bond."""

from _o3_02_draw import FULL, page, BACK, FREE, lines, OUT, SMALL_RING, tint, words, figure


@figure("o3-02-misconception-energy-in-the-bond", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left, a bond drawn as a box full of energy, crossed out. Right, a bond drawn as a debt under the level of two "
            "free pieces. The bond in an open chain is 364 kilojoules per mole deep, and the bond in the strained ring only "
            "274.")
def misconception_energy_in_the_bond(c):
    page(c, FULL, 2.55)
    words(c, 2.6, 5.95, "a bond as a full box")
    c.rounded_rect(1.3, 2.9, 3.9, 4.9, 0.12, fill=tint(OUT, 0.55), color=OUT, width=1.4)
    words(c, 2.6, 3.2, "energy", "ink")
    c.segment((0.9, 2.5), (4.3, 5.3), color="#BE123C", width=2.2)
    c.segment((0.9, 5.3), (4.3, 2.5), color="#BE123C", width=2.2)
    lines(c, 2.6, 1.45, ["To break it would give energy.", "No measurement shows this."], "mutedtext")
    c.segment((5.6, 0.4), (5.6, 6.2), color="muted", width=0.6)
    words(c, 9.5, 5.95, "a bond as a debt")
    c.segment((6.2, 5.2), (13.1, 5.2), color="ink", width=1.8)
    words(c, 13.1, 5.46, "two free pieces", "ink", pos="left")
    for x, depth, ink, rows in ((7.9, 364, FREE, ["an open chain"]), (11.3, 274, SMALL_RING, ["a ring of three"])):
        y = 5.2 - 0.0098 * depth
        c.polygon([(x - 0.8, 5.2), (x + 0.8, 5.2), (x + 0.8, y), (x - 0.8, y)], fill=tint(ink, 0.8), color=None, layer=BACK)
        c.segment((x - 0.8, y), (x + 0.8, y), color=ink, width=2.2)
        c.arrow((x, y + 0.04), (x, 5.16), color=ink, width=1.0)
        words(c, x + 0.14, (y + 5.2) / 2, str(depth), ink, pos="right")
        lines(c, x, y - 0.32, rows, ink)
    words(c, 9.6, 0.55, "The arrow is the cost of breaking, in kJ/mol.", "mutedtext")
