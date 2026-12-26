"""O3, Chapter 2: which hydrogen goes first."""

from _o3_02_draw import FULL, page, bond_letters, LARGE_RING, SMALL_RING, words, figure


INKS = {"end": LARGE_RING, "chain": SMALL_RING, "branch": "#BE123C"}


@figure("o3-02-which-hydrogen-goes-first", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="2-Methylbutane with all its atoms. Nine hydrogen atoms sit on the three end carbon atoms, two on the carbon atom "
            "in the chain, and one at the branch. The model energies are 421 kilojoules per mole at an end, 413 in the chain "
            "and 400 at the branch.")
def which_hydrogen_goes_first(c):
    page(c, FULL, 2.05)
    o, s = (1.4, 1.75), 1.25
    at = lambda p: (o[0] + s * p[0], o[1] + s * p[1])
    carbon = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (3, 0), 5: (1, 1)}
    h = {(1, "end"): [(-0.75, 0), (0, 0.75), (0, -0.75)], (2, "branch"): [(0, -0.75)], (3, "chain"): [(0, 0.75), (0, -0.75)],
         (4, "end"): [(0.75, 0), (0, 0.75), (0, -0.75)], (5, "end"): [(-0.75, 0), (0, 0.75), (0.75, 0)]}
    for a, b in ((1, 2), (2, 3), (3, 4), (2, 5)):
        c.segment(at(carbon[a]), at(carbon[b]), color="ink", width=1.2)
    for (n, kind), places in h.items():
        for d in places:
            q = (carbon[n][0] + d[0], carbon[n][1] + d[1])
            c.segment(at(carbon[n]), at(q), color=INKS[kind], width=2.2)
            bond_letters(c, at(q), "H", 0.2, INKS[kind])
    for p in carbon.values():
        bond_letters(c, at(p), "C", 0.2)
    for k, (kind, t, e) in enumerate((("end", "nine at the ends", "421"), ("chain", "two in the chain", "413"), ("branch", "one at the branch", "400"))):
        y = 3.5 - 1.0 * k
        c.segment((7.6, y), (8.3, y), color=INKS[kind], width=2.2)
        words(c, 8.5, y, t, pos="right")
        words(c, 12.9, y, e, INKS[kind], pos="left")
    words(c, 12.9, 4.3, "kJ/mol", "mutedtext", pos="left")
