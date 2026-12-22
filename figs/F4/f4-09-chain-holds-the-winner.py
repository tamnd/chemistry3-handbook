"""F4, Chapter 9, fig:grp-winner-chain. The longest chain and the chain with the winner in 2-ethylbutan-1-ol."""

from _f4_groups import KINDS, cross, glow, has, hook, page, skeleton
from _f4_tags import MARK, STRUT

from chb.figlib import FULL, figure, molecules

# atoms: 1, 2, 3, 4, 5 the longest chain, 6 the C with OH on atom 3, 7 the O
MOL = has(molecules.structure("structures/2-ethylbutan-1-ol.yaml"), "alcohol")


@figure("f4-09-chain-holds-the-winner", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="The skeleton of 2-ethylbutan-1-ol twice. On the left a band covers the longest chain of five carbons, which does "
            "not touch the carbon with the OH, and there is a cross. On the right a band covers the chain of four carbons "
            "that begins at the carbon with the OH, and there is a hook with the name 2-ethylbutan-1-ol.")
def chain_holds_the_winner(c):
    page(c, FULL, 2.1)
    for x, chain, mark, first, second in ((3.4, [1, 2, 3, 4, 5], cross, "five carbons, no OH on it", "the ending would have no place"), (10.0, [6, 3, 2, 1], hook, "four carbons with the OH", "2-ethylbutan-1-ol")):
        d = skeleton(c, MOL, (x, 3.6), 0.95)
        glow(c, d, chain, MARK, 0.25, 0.75)
        glow(c, d, [7], KINDS["alcohol"].colour, 0.25)
        c.text((x, 1.15), STRUT + first)
        mark(c, x - 2.6, 1.15)
        c.text((x, 0.55), STRUT + second, size="footnotesize", color="mutedtext")
