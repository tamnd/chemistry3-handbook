"""O1, Chapter 2, fig:drw-triolein. One molecule of a fat: three chains on a frame of three carbon atoms."""

from _o1_02 import KINDS, has, light, page, record, rings_and_doubles, skeleton
from chb.figlib import FULL, figure

H = 3.05
MOL = has(record("triolein"), *("ester",) * 3, *("double",) * 3)


@figure("o1-02-three-chains-one-head", size=(FULL, H), aspect="auto", kind="structure",
        alt="Triolein: three carbon atoms in the middle, and on each of them an ester group with a chain of 18 carbon atoms. Each chain has one "
            "double bond. The three ester groups and the three double bonds stand on bands of colour.")
def three_chains(c):
    page(c, FULL, H)
    assert MOL.formula == "C57H104O6" and rings_and_doubles(MOL) == 6
    light(c, skeleton(c, MOL, (6.7, 3.85), bond=0.43), r=0.17)
    for x, y, k, words in ((0.4, 7.1, "ester", "three ester groups"), (0.4, 6.55, "double", "three double bonds")):
        c.circle((x, y), 0.13, n=24, fill=KINDS[k].colour, color=None)
        c.text((x + 0.25, y), words, pos="right", gap=0, color=KINDS[k].colour)
