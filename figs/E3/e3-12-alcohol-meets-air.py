"""E3, Chapter 12, fig:mbc-alcohol-air. Ethanol, ethanal, its hydrate and acetic acid, with the oxidation number of the carbon that changes."""

from _e3_12 import (
    FULL,
    GREY,
    PROTEIN,
    WATER,
    arrow,
    atom,
    draw,
    figure,
    lines,
    page,
    panel,
    words,
)


@figure("e3-12-alcohol-meets-air", size=(FULL, 2.9), aspect="auto", kind="mechanism",
        alt="Four molecules from left to right: ethanol, ethanal, the hydrate of ethanal, and acetic acid. The first arrow takes "
            "two hydrogen atoms off, the second adds water, the third takes two hydrogen atoms off again. Both pairs of hydrogen go "
            "down to oxygen from the air and become water. The numbers of the carbon are minus one, plus one, plus one and plus "
            "three.")
def alcohol_meets_air(c):
    page(c, FULL, 2.9)
    xy = {1: (0, 0), 2: (0.87, 0.5), 3: (0.87, 1.5), 4: (1.73, 0)}
    MOLS = (("[CH3:1][CH2:2][OH:3]", "ethanol", "$-1$", 0.45), ("[CH3:1][CH:2]=[O:3]", "ethanal", "$+1$", 3.95), ("[CH3:1][CH:2]([OH:3])[OH:4]", "the hydrate", "$+1$", 7.0), ("[CH3:1][C:2](=[O:3])[OH:4]", "acetic acid", "$+3$", 11.0))
    for smiles, name, number, x in MOLS:
        at = draw(c, smiles, xy, x, 4.4, bond=0.8)[1]
        p = at(2)
        c.circle((p[0], p[1]), 0.16, color=PROTEIN, width=1.4)
        mid = x + (0.4 if ":4]" not in smiles else 0.7)
        words(c, mid, 6.65, name)
        c.text((p[0], 3.55), number, pos="center", gap=0, color=PROTEIN)
    for a, b in ((2.05, 3.55), (5.1, 6.6), (9.1, 10.6)):
        arrow(c, (a, 4.8), (b, 4.8))
    atom(c, 5.85, 5.2, "+H_2O", WATER)
    for x in (2.8, 9.85):
        atom(c, x, 5.2, "-2H")
        c.path([(x, 4.55), (x, 1.75)], color=GREY, width=1.4, dash="dashed", arrow="->")
    panel(c, 0.3, 0.35, 13.1, 1.6, WATER)
    atom(c, 6.33, 0.97, r"4\;H + O_2 \rightarrow 2\;H_2O", WATER)
    lines(c, 6.33, 2.4, ("all four hydrogen atoms go to", "one molecule of oxygen, O₂"), color="mutedtext")
