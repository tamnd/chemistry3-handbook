"""E3, Chapter 7, fig:oil-spread. Three drawings of one radical: the single electron is on carbon 9, 11 or 13."""

from _e3_07 import FULL, INK, RAD, bond, chain, draw, figure, flat, page, spin, words


@figure("e3-07-spread-electron", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Three drawings of the same piece of a chain with five carbon atoms in a row, joined by double-headed arrows. The red "
            "dot of the single electron is on carbon 9 in the first, on carbon 11 in the second and on carbon 13 in the third, and "
            "the double bonds move with it.")
def spread(c):
    page(c, FULL, 2.1)
    forms = (("[CH3:1][CH2:2][CH:3]=[CH:4][CH:5]=[CH:6][CH3:7]", 2), ("[CH3:1][CH:2]=[CH:3][CH2:4][CH:5]=[CH:6][CH3:7]", 4), ("[CH3:1][CH:2]=[CH:3][CH:4]=[CH:5][CH2:6][CH3:7]", 6))
    xy = flat([-90, -30, 30, -30, 30, 90])
    for k, (smiles, single) in enumerate(forms):
        x = 0.85 + 4.55 * k
        d, at = draw(c, smiles, xy, x, 4.35, bond=0.82)
        p = at(single)
        up = 0.2 if single == 4 else -0.2
        spin(c, p[0], p[1] + up, 0.09)
        for m, name in ((2, "9"), (4, "11"), (6, "13")):
            q = at(m)
            words(c, q[0], q[1] - 0.62 if m != 4 else q[1] - 0.45, name, color=RAD if m == single else "mutedtext")
        words(c, x + 1.42, 1.65, f"on carbon {(9, 11, 13)[k]}")
        if k:
            c.arrow((x - 1.35, 3.4), (x - 0.35, 3.4), color=INK, both=True)
        assert d is not None
    words(c, 6.73, 0.7, "one particle, and the chain goes on at both ends", color="mutedtext")
