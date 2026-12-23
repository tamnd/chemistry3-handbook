"""Q1, Chapter 11, fig:pic-both-on-the-plane. Both electrons in one orbital, on the plane of two electrons, at 4 bohr."""

from _q1_11 import FIRST, INK, NARROW, figure, molecule, page, pair, plane, text

H = 3.3
F = pair(4.0, 1, 1)
TOP = F(2, 2)
assert abs(F(2, -2) - TOP) < 1e-12 and abs(F(-2, -2) - TOP) < 1e-12


@figure("q1-11-both-on-the-plane", size=(NARROW, H), kind="graph",
        alt="A square plane with electron 1 to the right and electron 2 upwards. Four equal hills of lines, each pointed like a diamond, stand at the corners A A, B B, A B and B A. The dashed diagonal, where both electrons are at one place, goes through the hills A A and B B.")
def four(c):
    page(c, NARROW, H)
    k, x, y = 0.68, 6.4, 4.5
    plane(c, (x, y), k, F, [TOP * v for v in (0.05, 0.1, 0.2, 0.4, 0.7)])
    r = 4.6 * k
    c.segment((x - r, y - r), (x + r, y + r), color=INK, width=0.7, dash="dashed")
    text(c, x, y - r - 0.7, "place of electron 1", gap=0, size="small")
    text(c, 0.1, y + 0.2, "place of", gap=0, pos="right", size="small")
    text(c, 0.1, y - 0.2, "electron 2", gap=0, pos="right", size="small")
    for px, t, a, b in ((11.2, 1, "both at B", ((), (1, 2))), (1.25, -1, "both at A", ((1, 2), ()))):
        molecule(c, px, y + t * 2 * k, 1.15, 0.55, *b, names=False)
        text(c, px, y + t * 2 * k - 0.85, a, gap=0)
        c.arrow((px - t * 0.98, y + t * 2 * k + 0.36), (x + t * 3.05 * k, y + t * 2 * k + 0.24), color=FIRST, width=0.9)
