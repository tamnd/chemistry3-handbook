"""F4, Chapter 11, fig:han-together. Z and E by the higher group of each end, and not by its size."""

from _f4_11 import BAD, GOOD, double, note, page

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("f4-11-high-ones-together", size=(WIDE, 1.85), aspect="auto", kind="drawing",
        alt="Two double bonds with CH3 and H at the left end and Cl and CH(CH3)2 at the right end. CH3 and Cl have a mark, because they are "
            "the higher group of their end. On the same side: Z. On opposite sides: E.")
def together(c):
    page(c, WIDE, 1.85)
    for x, right, want, words in ((2.55, ("Cl", "CH(CH3)2"), "Z", "the higher ones together"),
                                  (8.0, ("CH(CH3)2", "Cl"), "E", "the higher ones apart")):
        double(c, (x, 2.75), ("CH3", "H"), right, want)
        c.text((x, 1.05), rf"\strut \emph{{\textbf{{{want}}}}}", color=GOOD if want == "Z" else BAD)
        note(c, (x, 0.5), words)
