"""O3, Chapter 14: like diborane."""

from _o3_14_draw import FULL, page, bond_letters, HELP, ion, words, figure


@figure("o3-14-like-diborane", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="At the left diborane: two boron atoms, each with two hydrogen atoms outside, and two hydrogen atoms in the "
            "middle with dotted lines to both boron atoms. At the right the bridged ion with dotted lines from C6 to C1 and "
            "C2.")
def like_diborane(c):
    page(c, FULL, 2.6)
    x, y = 3.2, 3.55
    b = {"L": (x - 1.05, y), "R": (x + 1.05, y)}
    for s, k in ((-1, "L"), (1, "R")):
        for u in (1, -1):
            h = (x + s * 2.1, y + 0.85 * u)
            c.segment(b[k], h, color="ink", width=1.7)
            bond_letters(c, h, "H", 0.24)
    for u in (1, -1):
        h = (x, y + 1.05 * u)
        for k in b:
            c.segment(b[k], h, color=HELP, width=2.0, dash="dotted")
        bond_letters(c, h, "H", 0.24, HELP)
    for q in b.values():
        bond_letters(c, q, "B", 0.26)
    ion(c, "bridge", (10.1, 3.6), 1.15)
    words(c, x, 1.15, "diborane")
    words(c, x, 0.6, "one pair for B, H and B, twice", "mutedtext")
    words(c, 10.1, 1.15, "the bridged ion")
    words(c, 10.1, 0.6, "one pair for C1, C6 and C2, once", "mutedtext")
