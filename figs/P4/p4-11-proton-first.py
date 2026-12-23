"""P4, Chapter 11, fig:hel-proton-first. Two elementary steps: an ester takes a proton, and then water comes to its carbon atom."""

from _p4_11 import FULL, page

from chb.figlib import figure, molecules

WAY = molecules.mechanism("mechanisms/methyl-ethanoate-acid-water.yaml")
BOND = 0.8


@figure("p4-11-proton-first", size=(FULL, 3.55), kind="mechanism",
        alt="Two frames. In the first, a free pair of the oxygen of the C=O of methyl ethanoate goes to a hydrogen atom of the oxonium ion, and the "
            "ester has the proton and the plus sign then; the arrow goes both ways. In the second, a free pair of a water molecule goes to the "
            "carbon atom, and a pair of the C=O goes to its oxygen.")
def steps(c):
    page(c, FULL, 3.55)
    for k, y, words, sign in ((0, 6.75, "step 1: the proton comes, fast, and can go again", "<=>"), (1, 2.3, "step 2: the water comes in, slow", "->")):
        y0, y1 = (4.75, 8.95) if k == 0 else (0.1, 4.55)
        c.rounded_rect(0.1, y0, 13.36, y1, 0.15, color="ink", width=1.0)
        c.text((0.35, y1 - 0.35), words, pos="right", gap=0)
        y = (y0 + y1) / 2 - 0.25
        for j, x in ((k, 3.0 if k == 0 else 4.0), (k + 1, 9.4 if k == 0 else 10.2)):
            only = [n for n in WAY.states[j].index]
            molecules.state(c, WAY, j + 1, (x, y - (0.35 if j != 2 else 0)), bond=BOND, arrows=j == k, pairs="all" if only else ())
        molecules.reaction_arrow(c, (6.0, y) if k == 0 else (6.6, y), sign, 1.0)
