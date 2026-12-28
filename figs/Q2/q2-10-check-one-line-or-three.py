"""Q2, Chapter 10, fig:irn-check-lines-one. Propane, propene and acetic acid with all their atoms."""

from _q2_10 import EXACT, FULL, GREY, MARK, SMALL, atoms, page, tint, words

from chb.figlib import figure


def model(c, at, atoms, bonds, name):
    x0, y0 = at
    spot = [(x0 + x, y0 + y) for _, x, y in atoms]
    for i, j, order in bonds:
        (ax, ay), (bx, by) = spot[i], spot[j]
        n = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
        ux, uy = -(by - ay) / n * 0.07, (bx - ax) / n * 0.07
        for s in ((0,) if order == 1 else (-1, 1)):
            c.segment((ax + s * ux, ay + s * uy), (bx + s * ux, by + s * uy), width=1.4)
    for (s, _, _), p in zip(atoms, spot):
        c.circle(p, 0.33 if s != "H" else 0.25, color="ink", width=0.8, fill={"C": tint(GREY, 0.75), "O": tint(EXACT, 0.75), "H": "white"}[s], layer=MARK)
        words(c, *p, s, size=SMALL)
    words(c, x0, 0.42 if name == "acetic acid" else 0.35, name)


@figure("q2-10-check-one-line-or-three", size=(FULL, 1.95), kind="structure",
        alt="Three structure formulas with all atoms. Propane: three carbon atoms in a chain and eight hydrogen atoms. Propene: a CH3 group, a CH group and a "
            "CH2 group with a double bond between the last two. Acetic acid: a CH3 group on a carbon atom with a double bond to one oxygen atom and a single "
            "bond to an OH group.")
def fig(c):
    page(c, FULL, 1.95)
    r = 1.05
    model(c, (2.35, 2.6), [("C", -r, 0), ("C", 0, 0), ("C", r, 0), ("H", -r, r), ("H", -r, -r), ("H", -1.85, 0), ("H", 0, r), ("H", 0, -r), ("H", r, r),
                           ("H", r, -r), ("H", 1.85, 0)],
          [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1), (2, 9, 1), (2, 10, 1)], "propane")
    model(c, (7.0, 2.6), [("C", -r, 0), ("C", 0, 0), ("C", r, 0), ("H", -r, r), ("H", -r, -r), ("H", -1.85, 0), ("H", 0, r), ("H", 1.65, 0.75),
                          ("H", 1.65, -0.75)],
          [(0, 1, 1), (1, 2, 2), (0, 3, 1), (0, 4, 1), (0, 5, 1), (1, 6, 1), (2, 7, 1), (2, 8, 1)], "propene")
    model(c, (11.4, 2.6), [("C", -0.7, 0), ("C", 0.45, 0), ("O", 1.05, 0.9), ("O", 1.05, -0.9), ("H", 1.85, -0.9), ("H", -0.7, r), ("H", -0.7, -r),
                           ("H", -1.5, 0)],
          [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1), (0, 5, 1), (0, 6, 1), (0, 7, 1)], "acetic acid")
