"""F4, Chapter 8, fig:chn-same-zigzag. Hexane in five drawings that do not look alike."""

from _f4_chain import CHAIN, bent, best_chain, dots, name_of, page, skeleton

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/hexane.yaml")
FIVE = ((bent(MOL, 30, -30, 30, -30, 30), 1.9), (bent(MOL, 60, 120, 60, 120, 60), 4.95), (bent(MOL, 30, -30, 30, 90, 30), 7.1),
        (bent(MOL, 30, -30, -90, -150, 150), 9.7), (bent(MOL, 90, 30, 90, 30, -30), 12.0))
assert name_of(MOL) == "hexane" and len(best_chain(MOL)) == 6


@figure("f4-08-same-zigzag", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="Five drawings of hexane: a level zigzag, a standing zigzag, a chain with a bend upwards, a chain bent round so far that its two "
            "ends nearly meet, and a stair. Each has six dots in one line without a fork.")
def same_zigzag(c):
    page(c, FULL, 1.45)
    for k, (mol, x) in enumerate(FIVE):
        d = skeleton(c, mol, (x, 2.15), bond=0.66)
        dots(c, d, range(1, 7), CHAIN)
        c.text((x, 0.3), rf"\strut {'abcde'[k]}", color="mutedtext")
