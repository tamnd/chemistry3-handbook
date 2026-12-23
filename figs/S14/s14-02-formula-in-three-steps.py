"""S14, Chapter 2, fig:giv-formula-in-three-steps. From the ions of magnesium and fluorine to the formula."""

from _s14_02 import MARK, STRUT, ion, page

from chb.figlib import FULL, figure


@figure("s14-02-formula-in-three-steps", size=(FULL, 1.55), kind="particles",
        alt="Step 1: the ions, magnesium with 2 plus and fluoride with one minus. Step 2: one magnesium ion and two fluoride ions, with the sum plus 2 minus 1 minus 1 is zero. "
            "Step 3: the formula MgF2.")
def formula_in_three_steps(c):
    page(c, FULL, 1.55)
    y = 2.35
    for k, words in enumerate(("1. the ions", "2. the sum is zero", "3. the formula")):
        c.text((2.15 + 4.6 * k, 3.6), STRUT + words, color=MARK)
        if k:
            c.arrow((4.6 * k - 0.62, y), (4.6 * k + 0.0, y), color="ink", width=1.8)
    ion(c, 1.45, y, True, 0.42, "Mg^{2+}")
    ion(c, 2.85, y, False, 0.55, "F^{-}")
    ion(c, 5.4, y, True, 0.42, "Mg^{2+}")
    ion(c, 6.6, y, False, 0.55, "F^{-}")
    ion(c, 7.9, y, False, 0.55, "F^{-}")
    c.label((6.7, 0.95), r"+2-1-1=0", pos="center")
    c.label((11.35, y), r"\mathrm{MgF_2}", pos="center", size="Large")
    c.text((11.35, 0.95), STRUT + "one Mg, two F")
