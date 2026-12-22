"""F4, Chapter 6, fig:dep-count. Three exchanges lead from L-alanine to the drawing of the example: an odd number."""

from _f4_06 import BAD, GOOD, hand, page

from chb.figlib import FULL, figure

PLACES = ((150, "-"), (30, "-"), (242, "w"), (298, "h"))
ROW = ((("CH3", "COOH", "NH2", "H"), "L", ("CH3", "NH2")), (("NH2", "COOH", "CH3", "H"), "D", ("COOH", "CH3")),
       (("NH2", "CH3", "COOH", "H"), "L", ("COOH", "H")), (("NH2", "CH3", "H", "COOH"), "D", ()))


@figure("f4-06-count-the-exchanges", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four drawings in a row. L-alanine. CH3 and NH2 exchanged. Then COOH and CH3 exchanged. Then COOH and H exchanged, "
            "which is the drawing of the example. The counts are 0, 1, 2 and 3.")
def count_the_exchanges(c):
    page(c, FULL, 1.75)
    for k, (names, want, stress) in enumerate(ROW):
        x = 1.7 + 3.36 * k
        hand(c, (x, 2.8), dict(zip(names, PLACES)), want=want, size=0.86, stress=stress)
        c.text((x, 1.05), str(k), color=GOOD if k % 2 == 0 else BAD)
        c.text((x, 0.55), "L-alanine" if k % 2 == 0 else "mirror image", color=GOOD if k % 2 == 0 else BAD)
        if k < 3:
            c.arrow((x + 1.38, 2.4), (x + 1.98, 2.4), color="muted")
