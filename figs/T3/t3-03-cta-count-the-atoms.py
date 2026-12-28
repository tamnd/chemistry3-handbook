"""T3, Chapter 3, fig:cta-count-atoms. Seven sums of formulas as bars; the moving figure shows one at a time."""

from _t3 import GONE, MASS, page, says, words
from _t3_03 import economy, split

from chb.figlib import figure

ROWS = (("ethene and acetic acid to ethyl acetate", r"C_2H_4 + C_2H_4O_2 \rightarrow C_4H_8O_2"),
        ("ethanol to ethyl acetate", r"2\,C_2H_6O \rightarrow C_4H_8O_2 + 2\,H_2"),
        ("acetic acid and ethanol to ethyl acetate", r"C_2H_4O_2 + C_2H_6O \rightarrow C_4H_8O_2 + H_2O"),
        ("citric acid and baking soda to sodium citrate", r"C_6H_8O_7 + 3\,NaHCO_3 \rightarrow Na_3C_6H_5O_7 + 3\,CO_2 + 3\,H_2O"),
        ("salt and limestone to soda", r"2\,NaCl + CaCO_3 \rightarrow Na_2CO_3 + CaCl_2"),
        ("methane and water to hydrogen", r"CH_4 + 2\,H_2O \rightarrow 4\,H_2 + CO_2"),
        ("water to hydrogen", r"2\,H_2O \rightarrow 2\,H_2 + O_2"))


@figure("t3-03-cta-count-the-atoms", size=(5.3, 3.6), kind="drawing",
        alt="Seven bars with their equations. The share in the product: ethene and acetic acid to ethyl acetate 100 percent; two ethanol to ethyl acetate and hydrogen 95.6; acetic acid and ethanol to ethyl acetate and water 83.0; citric acid and baking soda to sodium citrate 58.1; salt and limestone to soda 48.9; methane and water to hydrogen 15.5; water to hydrogen 11.2.")
def seven(c):
    page(c, 5.3, 3.6)
    for i, (key, text) in enumerate(ROWS):
        y = 8.0 - 1.13 * i
        words(c, 0.45, y + 0.2, str(i + 1))
        c.text((0.85, y + 0.62), rf"$\mathrm{{{text}}}$", pos="right", gap=0, box=(8.5, 0.45))
        split(c, 0.9, y, 10.2, 0.36, economy(key) / 100)
        words(c, 11.3, y + 0.18, f"{economy(key):.1f}\\%" if economy(key) < 99.99 else "100\\%", pos="right", colour=MASS)
    words(c, 0.9, 0.35, "in the product", pos="right", colour=MASS)
    words(c, 4.0, 0.35, "hatched: leaves", pos="right", colour=GONE)
    says(c, 13.2, 0.35, "computed from the formulas")
