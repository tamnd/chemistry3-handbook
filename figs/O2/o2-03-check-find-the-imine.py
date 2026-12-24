"""O2, Chapter 3, fig:imi-stories. Three pieces of large molecules for the check: two imines and one amide."""
# A: the end of a lysine that an enzyme has turned into an aldehyde, with a lysine of the next thread. B: an amide. C: pyridoxal phosphate on a
# lysine of an enzyme (record pyridoxal-phosphate)

from _o2_03 import FULL, card, figure, general, page, record, tag, wavy

H = 1.75
RING = "[CH3:1][C:2]1=[N:3][CH:4]=[C:5]([CH2:6][O:7][P:8](=[O:9])([O-:10])[O-:11])[C:12]([CH:13]=[N:14][CH2:20][CH3:21])=[C:15]1[OH:16]"
B = 0.52


def zigzag(n):
    return {k + 1: (0.866 * k, 0.5 * (k % 2)) for k in range(n)}


@figure("o2-03-check-find-the-imine", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three pieces with wavy lines at their ends, A, B and C. A: a chain with a C=N in it. B: a chain with C=O, and beside this carbon atom an NH. "
            "C: a ring with a phosphate group, and at the ring a CH=N that goes on into a chain.")
def stories(c):
    page(c, FULL, H)
    for t, x0, x1 in (("A", 0.1, 4.25), ("B", 4.4, 7.9), ("C", 8.05, 13.36)):
        card(c, x0, 0.1, x1, 4.3)
        tag(c, x0 + 0.38, 3.92, t)
    d, at = general(c, "[CH3:1][CH2:2][CH:3]=[N:4][CH2:5][CH3:6]", 2.18, 2.0, xy=zigzag(6), bond=B, middle=True)
    wavy(c, at(1), 210, 0.75)
    wavy(c, at(6), 30, 0.75)
    d, at = general(c, "[CH3:1][C:2](=[O:7])[NH:3][CH3:4]", 6.15, 2.1, xy=zigzag(4) | {7: (0.866, 1.5)}, bond=B, middle=True)
    wavy(c, at(1), 210, 0.75)
    wavy(c, at(4), 30, 0.75)
    xy = {n + 1: tuple(p) for n, p in enumerate(record("pyridoxal-phosphate").xy)}
    u = (xy[13][0] - 0.866, xy[13][1] + 0.5)
    d, at = general(c, RING, 10.7, 1.4, xy=xy | {14: u, 20: (u[0], u[1] + 1), 21: (u[0] + 0.866, u[1] + 1.5)}, bond=B, anchor=5)
    wavy(c, at(21), -30, 0.75)
