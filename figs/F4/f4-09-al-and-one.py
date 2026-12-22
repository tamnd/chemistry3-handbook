"""F4, Chapter 9, fig:grp-al-and-one. The C=O on each of the four carbons of a chain gives two substances."""

from _f4_chain import numbers
from _f4_groups import KINDS, MARK, bent, ending, has, marked, page

from chb.figlib import FULL, figure, molecules

AL = has(molecules.structure("structures/butanal.yaml"), "aldehyde")
ONE = has(molecules.structure("structures/butan-2-one.yaml"), "ketone")
FOUR = ((bent(AL, 150, 210, 150, 210), [4, 3, 2, 1], "butanal", "al", "aldehyde", "count from the left"),
        (bent(ONE, 210, 150, 210, 90), [4, 3, 2, 1], "butan-2-one", "one", "ketone", "count from the left"),
        (bent(ONE, -30, 30, -30, 90), [4, 3, 2, 1], "butan-2-one", "one", "ketone", "count from the right"),
        (bent(AL, 30, -30, 30, -30), [4, 3, 2, 1], "butanal", "al", "aldehyde", "count from the right"))


@figure("f4-09-al-and-one", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four drawings of a chain with four carbons. The C=O sits at the first, the second, the third and the fourth "
            "carbon. The first and the last are butanal, numbered from the left and from the right. The second and the third "
            "are butan-2-one, again numbered from the left and from the right.")
def al_and_one(c):
    page(c, FULL, 1.75)
    for k, (mol, chain, name, tail, kind, say) in enumerate(FOUR):
        x = 1.75 + 3.33 * k
        d = marked(c, mol, (x, 2.95), bond=0.72, r=0.22)
        numbers(c, d, chain, MARK)
        ending(c, (x, 1.0), name, tail, kind)
        c.text((x, 0.45), rf"\strut {say}", color="mutedtext")
    c.segment((6.73, 0.3), (6.73, 4.2), color="muted", width=0.6)
