"""O1, Chapter 3, fig:whe-check-order. Four acids with one chlorine atom each, for the check question."""

from _o1_03 import molecules, page, pka, put, words

from chb.figlib import FULL, figure

FOUR = [("A", molecules.structure("structures/3-chloropropanoic-acid.yaml"), "3-chloropropanoic acid"),
        ("B", molecules.structure("structures/chloroethanoic-acid.yaml"), "chloroethanoic acid"),
        ("C", molecules.structure("structures/4-chloropentanoic-acid.yaml"), "4-chloropentanoic acid"),
        ("D", molecules.structure("structures/2-chloropropanoic-acid.yaml"), "2-chloropropanoic acid")]
V = {k: pka(name) for k, _, name in FOUR}
assert V["B"] < V["D"] < V["B"] + 0.05 and V["D"] + 1 < V["A"] < V["C"]


@figure("o1-03-check-order-the-chlorides", size=(FULL, 2.5), kind="structure",
        alt="Four skeletal formulas. A: chlorine on the end carbon of propanoic acid, two carbons from the acid group. B: chloroethanoic acid, chlorine on the "
            "carbon beside the acid group. C: chlorine on carbon 4 of pentanoic acid. D: chlorine on carbon 2 of propanoic acid.")
def check_order(c):
    page(c, FULL, 2.5)
    for k, (letter, mol, name) in enumerate(FOUR):
        x, y = 1.2 + 6.5 * (k % 2), 5.2 - 3.0 * (k // 2)
        d = put(c, lambda cc, p: molecules.skeletal(cc, mol, p, bond=0.85), x + 0.4, y)
        words(c, x - 0.3, y, letter)
        words(c, x + 1.8, d.box[1] - 0.4, name, "mutedtext")
