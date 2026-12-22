"""F4, Chapter 3, fig:sal-salts-of-the-home. Eight packets with a salt of two elements in each."""

from _f4_label import packet
from _f4_tags import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SALTS = (("table salt", "sodium", "chloride", "NaCl"), ("low-sodium salt", "potassium", "chloride", "KCl"),
         ("toothpaste", "sodium", "fluoride", "NaF"), ("iodised salt", "potassium", "iodide", "KI"),
         ("road salt", "calcium", "chloride", "CaCl2"), ("for tofu", "magnesium", "chloride", "MgCl2"),
         ("skin cream", "zinc", "oxide", "ZnO"), ("for heartburn", "magnesium", "oxide", "MgO"))


@figure("f4-03-salts-of-the-home", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Eight packets with the use and the salt. Table salt: sodium chloride, NaCl. Low-sodium salt: potassium "
            "chloride, KCl. Toothpaste: sodium fluoride, NaF. Iodised salt: potassium iodide, KI. Road salt: calcium "
            "chloride, CaCl2. For tofu: magnesium chloride, MgCl2. Skin cream: zinc oxide, ZnO. For heartburn: "
            "magnesium oxide, MgO.")
def salts_of_the_home(c):
    page(c, FULL, 2.6)
    for i, (use, metal, other, formula) in enumerate(SALTS):
        packet(c, 0.15 + 3.35 * (i % 4), 3.6 - 3.3 * (i // 4), 3.05, 2.55, use,
               [(metal, False), (other, False), (ch.tex(formula), True)])
