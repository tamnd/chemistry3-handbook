"""F4, Chapter 1, fig:nam-problem-labels. Eight packets for a problem: three of them hold sodium carbonate without water."""

from _f4_label import packet
from _f4_names import COUNT, WASHING, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert round(WASHING, 2) == 105.99


@figure("f4-01-problem-eight-labels", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Eight packets with the letters A to H. A: soda ash, Na2CO3. B: caustic soda, NaOH. C: sodium carbonate, 105.99 g/mol. "
            "D: baking soda, NaHCO3. E: potash, K2CO3. F: washing soda crystals, Na2CO3 with ten waters. G: E 500(i), number 497-19-8. "
            "H: soda water, CO2 in water.")
def problem_eight_labels(c):
    page(c, FULL, 2.85)
    rows = ([("Soda ash", 0), (ch.tex("Na2CO3", ""), 1)], [("Caustic soda", 0), (ch.tex("NaOH", ""), 1)],
            [("Sodium carbonate", 0), (r"105.99\ \mathrm{g/mol}", 1)], [("Baking soda", 0), (ch.tex("NaHCO3", ""), 1)],
            [("Potash", 0), (ch.tex("K2CO3", ""), 1)], [("Washing soda", 0), (r"\mathrm{Na_2CO_3\cdot 10\,H_2O}", 1)],
            [("E 500(i)", 0), ("No. 497-19-8", 0)], [("Soda water", 0), (r"\mathrm{CO_2}\ \text{in water}", 1)])
    for k, lines in enumerate(rows):
        packet(c, 0.1 + 3.36 * (k % 4), 3.95 - 3.4 * (k // 4), 3.15, 2.2, "ABCDEFGH"[k], lines, COUNT)
