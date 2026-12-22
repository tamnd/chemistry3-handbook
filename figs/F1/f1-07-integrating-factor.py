"""F1, Chapter 7, fig:req-integrating-factor. The factor turns the slope and the loss into the slope of one product."""

from _f1_07 import A, B

from chb.figlib import FULL, figure, tint

E = r"\,\mathrm{e}^{k_2t}"
SLOPE = r"\dfrac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t}"


@figure("f1-07-integrating-factor", size=(FULL, 2.9), kind="drawing",
        alt="Three lines. First: slope of B plus the loss k2 B equals the gain k1 A. Second: each term times e to the k2 t. Third: the two "
            "terms on the left are the slope of one product, B times e to the k2 t.")
def integrating_factor(c):
    rows = (6.9, 4.1, 1.2)
    c.polygon([(0, 0), (10.0, 0), (10.0, 8.1), (0, 8.1)], fill=tint(B, 0.88), color="none", width=0)
    c.polygon([(10.8, 0), (15.0, 0), (15.0, 8.1), (10.8, 8.1)], fill=tint(A, 0.85), color="none", width=0)
    for y, end in zip(rows[:2], ("", E)):
        c.label((2.6, y), SLOPE + end, pos="center")
        c.label((5.1, y), "+", pos="center")
        c.label((7.5, y), r"k_2[\mathrm{B}]" + end, pos="center")
        c.label((10.4, y), "=", pos="center")
        c.label((12.9, y), r"k_1[\mathrm{A}]" + end, pos="center")
    c.label((5.1, rows[2]), r"\dfrac{\mathrm{d}}{\mathrm{d}t}\left([\mathrm{B}]" + E + r"\right)", pos="center")
    c.label((10.4, rows[2]), "=", pos="center")
    c.label((12.9, rows[2]), r"k_1[\mathrm{A}]" + E, pos="center")
    for x in (2.6, 7.5):
        c.arrow((x, 3.05), (5.1 + (x - 5.1) * 0.3, 2.25), color=B, width=1.0)
    for y, one, two in ((rows[0], "the rule, with the", "loss on the left"), (rows[1], "times the factor", "on both sides"),
                        (rows[2], "two terms are", "one slope")):
        c.text((15.5, y + 0.35), one, pos="right", gap=0)
        c.text((15.5, y - 0.35), two, pos="right", gap=0)
    c.view(-0.1, 20.6, -0.1, 8.2)
