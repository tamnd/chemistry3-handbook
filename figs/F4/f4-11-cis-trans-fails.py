"""F4, Chapter 11, fig:han-cis-fails. Four different groups, and a cis form that is E."""

from _f4_11 import BAD, GOOD, double, note, page

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("f4-11-cis-trans-fails", size=(WIDE, 1.85), aspect="auto", kind="drawing",
        alt="Left: a double bond with F and H at one end and Cl and Br at the other. No two groups are equal, and the letter is Z. Right: "
            "2-bromobut-2-ene with both CH3 groups above. The CH3 groups are cis, and the letter is E, because Br is the higher group "
            "of its end.")
def fails(c):
    page(c, WIDE, 1.85)
    double(c, (2.55, 2.75), ("H", "F"), ("Cl", "Br"), "Z")
    note(c, (2.55, 1.05), "cis or trans to what?", "ink")
    c.text((2.55, 0.5), r"\strut \emph{\textbf{Z}}", color=GOOD)
    double(c, (8.0, 2.75), ("CH3", "H"), ("CH3", "Br"), "E")
    note(c, (8.0, 1.05), r"the two $\mathrm{CH_3}$ are cis", "ink")
    c.text((8.0, 0.5), r"\strut \emph{\textbf{E}}", color=BAD)
