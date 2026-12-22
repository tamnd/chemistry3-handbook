"""F4, Chapter 1, fig:nam-six-labels. Six labels for the check of Section 1.1: four of them are baking soda."""

from _f4_label import packet
from _f4_names import MARK, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f4-01-which-is-the-same", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Six packets with the letters A to F. A: bicarbonate of soda, number 144-55-8. B: washing soda crystals, Na2CO3 with "
            "ten waters. C: sodium bicarbonate, NaHCO3. D: potassium bicarbonate, KHCO3. E: raising agent E 500(ii). F: "
            "sodium hydrogencarbonate, 84.01 g/mol.")
def which_is_the_same(c):
    page(c, FULL, 2.95)
    rows = ([("Bicarbonate of soda", 0), ("No. 144-55-8", 0)], [("Washing soda", 0), (r"\mathrm{Na_2CO_3\cdot 10\,H_2O}", 1)],
            [("Sodium bicarbonate", 0), (ch.tex("NaHCO3", ""), 1)], [("Potassium bicarbonate", 0), (ch.tex("KHCO3", ""), 1)],
            [("Raising agent", 0), ("E 500(ii)", 0)], [("Sodium hydrogencarbonate", 0), (r"84.01\ \mathrm{g/mol}", 1)])
    for k, lines in enumerate(rows):
        packet(c, 0.1 + 4.5 * (k % 3), 4.25 - 3.55 * (k // 3), 4.2, 2.25, "ABCDEF"[k], lines, MARK)
