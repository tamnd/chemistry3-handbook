"""M1, Chapter 4, fig:stg-error-one-chain-eats-all. Forty units and twenty links in the wrong and in the right picture."""

from _m1_04 import RIGHT, WRONG, cross, crowd, hook, pack, page, words

from chb.figlib import FULL, figure


@figure("m1-04-error-one-chain-eats-all", size=(FULL, 1.6), kind="particles",
        alt="Left, with a cross: one chain of 21 squares and nineteen single squares. Right, with a hook: twenty pieces, the longest with five squares, many pairs and single ones. Under both: twenty links, mean 2.")
def eats(c):
    page(c, FULL, 1.6)
    wrong, right = [21] + [1] * 19, crowd(40, 20, 3)
    assert sum(wrong) == sum(right) == 40 and len(wrong) == len(right) == 20
    for x, chains in ((0.4, wrong), (7.4, right)):
        pack(c, x, 2.85, chains, 22, step=0.255, high=0.42)
        words(c, x + 2.8, 0.55, "20 links, 20 molecules, mean 2")
    cross(c, 0.6, 3.5, 0.17, WRONG, 2.0)
    hook(c, 7.6, 3.5, 0.2, RIGHT, 2.0)
    words(c, 1.0, 3.5, "one chain eats all", pos="right")
    words(c, 8.0, 3.5, "any two can join", pos="right")
    c.segment((6.7, 0.3), (6.7, 3.75), color="light", width=0.8)
