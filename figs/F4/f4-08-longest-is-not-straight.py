"""F4, Chapter 8, fig:chn-not-straight. 3-Methylhexane in three drawings, with the longest chain on a band."""

from _f4_chain import along, bent, best_chain, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/3-methylhexane.yaml")
CHAIN = best_chain(MOL)
THREE = ((along(MOL), 2.5, "level: easy to see"), (bent(MOL, 150, 90, 150, 30, -30, 30), 6.75, "five are level, and six are the chain"),
         (bent(MOL, 90, 30, 90, -30, -90, -30), 11.1, "no part is level"))
assert name_of(MOL) == "3-methylhexane" and len(CHAIN) == 6
level = THREE[1][0].xy
assert [n for n in range(1, 8) if abs(level[n - 1][1] - level[2][1]) < 0.6] == [3, 4, 5, 6, 7]


@figure("f4-08-longest-is-not-straight", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="Three drawings of 3-methylhexane with the longest chain, six carbons, on a coloured band. In the first the chain is a level "
            "zigzag. In the second a level zigzag has five carbons, and the chain of six turns off downwards. In the third the chain winds.")
def longest_is_not_straight(c):
    page(c, FULL, 1.6)
    for mol, x, say in THREE:
        skeleton(c, mol, (x, 2.45), highlight=CHAIN)
        c.text((x, 0.45), rf"\strut {say}", color="mutedtext")
