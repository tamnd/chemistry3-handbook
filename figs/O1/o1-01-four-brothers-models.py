"""O1, Chapter 1, fig:car-four-models. The four models of the lab, in clay of two colours, without their hydrogens."""

from _o1_01 import FOUR, STRUT, clay, holder, page, read

from chb.figlib import FULL, figure

COLOURS = "real"
BALLS = {"C": "#4B5563", "Br": "#A63D1F"}


@figure("o1-01-four-brothers-models", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="Four models of clay balls and toothpicks. Each has four grey balls and one red-brown ball. In the first the red-brown ball sits at the end of a chain of four, in the second on "
            "the second ball of the chain, in the third at the end of a branched model, and in the fourth in its middle.")
def four_models(c):
    page(c, FULL, 1.75)
    for k, name in enumerate(FOUR):
        mol, x = read(name), 1.72 + 3.34 * k
        at = clay(c, mol, (x, 2.75), 0.5, BALLS)
        assert len(at) == 5 and len(mol.bonds) == 4
        c.text((x, 0.95), STRUT + f"model {k + 1}")
        c.text((x, 0.45), STRUT + f"{holder(mol)[1]} at the marked ball", color="mutedtext")
        n = holder(mol)[0]
        c.circle(tuple(at[n - 1]), 0.29, n=40, color="#0F6868", width=1.4)
