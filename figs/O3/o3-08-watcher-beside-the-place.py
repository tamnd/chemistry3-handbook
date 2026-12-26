"""O3, Chapter 8, fig:kie-watcher. A carbon atom loses X, and a coloured hydrogen atom stays beside the place."""

from _o3_08 import HEAVY, OUT, atom, bond, figure, page, say, tint
@figure("o3-08-watcher-beside-the-place", size=(4.77, 1.85), aspect="auto", kind="structure",
        alt="A carbon atom in the middle with X to its right, and an arrow that shows X going away along a dashed bond. The coloured hydrogen atom "
            "over the carbon atom is named alpha. The next carbon atom to the left carries a hydrogen atom that is named beta.")
def watcher(c):
    page(c, 4.77, 1.85)
    m, x, h, n, g = (6.0, 2.1), (7.9, 2.1), (6.0, 3.5), (4.2, 2.1), (4.2, 3.5)
    c.circle(h, 0.36, fill=tint(HEAVY, 0.75), color=HEAVY, width=1.2)
    for p, t, ink in ((m, "C", "ink"), (x, "X", OUT), (h, "H", "ink"), (n, "C", "ink"), (g, "H", "ink")):
        atom(c, p, t, ink)
    bond(c, m, x, "half", 0.24, 0.24)
    bond(c, m, h, a=0.24, b=0.4)
    bond(c, n, m, a=0.24, b=0.24)
    bond(c, n, g, a=0.24, b=0.24)
    bond(c, m, (6.35, 1.0), "front", 0.26, 0)
    bond(c, n, (3.1, 1.6), a=0.24, b=0)
    bond(c, n, (4.5, 1.0), "front", 0.26, 0)
    c.arrow((8.3, 2.1), (9.6, 2.1), color=OUT, width=1.2)
    say(c, 9.75, 2.1, "X goes", OUT, "right")
    say(c, 6.55, 3.5, "α: the watcher", HEAVY, "right")
    say(c, 3.75, 3.5, "β: one place further", "mutedtext", "left")
