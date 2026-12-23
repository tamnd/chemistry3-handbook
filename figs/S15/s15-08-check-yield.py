"""S15, Chapter 8, fig:yld-check-yield. Four notes from a lab, two from a sum and two from a scale."""

from _s15 import page
from _s15_08 import M, paper

from chb.figlib import FULL, figure

assert f"{5.0 * M['CaO'] / M['CaCO3']:.1f} {0.020 * M['NaCl']:.2f}" == "2.8 1.17"


@figure("s15-08-check-yield", size=(FULL, 1.55), kind="drawing",
        alt="Four notes. A: CaCO3 to CaO plus CO2, 5.0 g of the stone, so 2.8 g of CaO. B: plate with powder less empty plate, 2.5 g. C: the display shows 1.09 g. D: 0.020 mol of NaCl can form, so 1.17 g.")
def f(c):
    page(c, FULL, 1.55)
    notes = (("A", (r"$\mathrm{CaCO_3 \to CaO + CO_2}$", "5.0 g of the stone,", "so 2.8 g of CaO")), ("B", ("plate with powder", "less empty plate:", "2.5 g")),
             ("C", ("After drying", "the display shows", "1.09 g.")), ("D", ("0.020 mol of NaCl", "can form,", "so 1.17 g")))
    for k, (head, lines) in enumerate(notes):
        paper(c, 1.8 + 3.3 * k, 1.95, 3.1, 3.0, lines, head)
