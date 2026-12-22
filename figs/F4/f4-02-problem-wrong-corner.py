"""F4, Chapter 2, fig:sym-problem-wrong-corner. Six pictures with a formula. Five of the formulas have a number in the wrong place."""

from _f4_signs import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

# what is in the picture (species, how many), and what the writer has put under it
CARDS = (("O2", 1, r"\mathrm{2\,O}"), ("O2-", 1, r"\mathrm{O_2^-}"), ("He", 3, r"\mathrm{He_3}"), ("H2O", 1, r"\mathrm{HO_2}"),
         ("NH3", 2, r"\mathrm{2\,NH_3}"), ("CO2", 2, r"\mathrm{C_2O_4}"))
SPOTS = {1: ((0, 0),), 2: ((0, 0.62), (0, -0.55)), 3: ((-0.55, 0.45), (0.55, 0.6), (0.05, -0.6))}


@figure("f4-02-problem-wrong-corner", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Six cards. 1: two oxygen atoms that touch, with the formula 2 O. 2: one oxygen with the charge 2 minus, with the formula O2 and "
            "one minus. 3: three helium atoms apart, with the formula He3. 4: one oxygen with two hydrogens, with the formula HO2. 5: two "
            "molecules, each a nitrogen with three hydrogens, with the formula 2 NH3. 6: two molecules, each a carbon with two oxygens, with "
            "the formula C2O4.")
def problem_wrong_corner(c):
    page(c, FULL, 1.75)
    for k, (what, n, tex) in enumerate(CARDS):
        x = 1.12 + 2.245 * k
        c.rounded_rect(x - 1.05, 0.1, x + 1.05, 4.35, 0.1, color="light", width=0.8)
        c.text((x - 0.8, 4.0), rf"\textbf{{{k + 1}}}", size="footnotesize")
        for u, v in SPOTS[n]:
            if what == "O2-":
                el.atom(c, (x, 2.5), "O", r=0.45, charge=-2)
            elif what == "He":
                el.atom(c, (x + u, 2.5 + v), "He", r=0.36)
            else:
                ch.molecule(c, (x + u, 2.5 + v), what, r=0.5 if n == 1 else 0.33, show="symbol", turn=0 if n == 1 or v > 0 else 25)
        c.label((x, 0.6), tex, pos="center", size="Large")
