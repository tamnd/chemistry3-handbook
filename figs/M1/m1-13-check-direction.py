"""M1, Chapter 13, fig:hrd-check-direction. Three pairs of samples that differ in one thing."""

from _m1_13 import page

from chb.figlib import FULL, figure
from chb.figlib import table


@figure("m1-13-check-direction", size=(FULL * 0.95, 1.7), kind="drawing",
        alt="Three rows with the samples a and b. Pair 1: a has a methyl group at each second carbon atom, and b has a ring there. Pair 2: a is dry nylon, and b is nylon with water between the chains. Pair 3: a has short chains "
            "of 5 kilograms per mole, and b has long chains of 500.")
def pairs(c):
    page(c, FULL * 0.95, 1.7)
    table.Table(c, [["1", "methyl groups at the side", "rings at the side"], ["2", "dry nylon", "nylon with water in it"], ["3", "short chains, 5 kg/mol", "long chains, 500 kg/mol"]],
                head=["pair", "sample a", "sample b"], widths=(1.6, 5.3, 5.3), height=0.9, at=(0.35, 4.05))
