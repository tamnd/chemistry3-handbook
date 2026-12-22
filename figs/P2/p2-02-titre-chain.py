"""P2, Chapter 2, fig:sol-titre-chain. From the titre to the grams of the label, one step after the other."""

from _p2_02 import ACID, BASE, tint
from _p2_02_acid import C_ACID, C_BASE, TITRE, V_ACID

from chb.figlib import FULL, figure

N = C_BASE * TITRE                               # mmol
GRAMS = C_ACID * 0.100 * 60.05
assert round(N, 2) == 4.16 and round(N / V_ACID, 3) == 0.832 and f"{GRAMS:.2f}" == "5.00"
BOXES = (("titre", "41.6 mL", BASE), ("hydroxide", "4.16 mmol", BASE), ("acid", "4.16 mmol", ACID),
         ("vinegar", "0.832 mol/L", ACID), ("in 100 mL", "5.00 g", ACID))
STEPS = (("× 0.100", "mol/L"), ("one", "to one"), ("÷ 5.00", "mL"), ("× 0.100 L", "× 60.05 g/mol"))


@figure("p2-02-titre-chain", size=(FULL, 1.05), kind="drawing",
        alt="Five boxes in a row. The titre, 41.6 mL, times 0.100 mol/L gives 4.16 mmol of hydroxide. One to one, that is 4.16 "
            "mmol of acid. Divided by 5.00 mL it is 0.832 mol/L in the vinegar. Times 0.100 L and 60.05 g/mol it is 5.00 g in "
            "100 mL.")
def titre_chain(c):
    w = 3.5
    gaps = (1.75, 1.45, 1.45, 3.1)
    x = 0.0
    for k, (one, two, colour) in enumerate(BOXES):
        c.rounded_rect(x, 0, x + w, 2.1, 0.2, width=0.7, color=colour, fill=tint(colour, 0.86))
        c.text((x + w / 2, 1.5), one)
        c.text((x + w / 2, 0.6), two)
        if k < 4:
            c.arrow((x + w + 0.1, 1.05), (x + w + gaps[k] - 0.1, 1.05), width=0.9)
            c.text((x + w + gaps[k] / 2, 2.6), STEPS[k][0], color="muted")
            c.text((x + w + gaps[k] / 2, -0.5), STEPS[k][1], color="muted")
            x += w + gaps[k]
