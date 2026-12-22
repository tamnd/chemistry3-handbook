"""F4, Chapter 9, fig:grp-formula-steps. The formula of 4-hydroxypent-2-enoic acid, piece by piece."""

from _f4_groups import KINDS, page
from _f4_tags import COUNT, MARK, STRUT, tag

from chb.figlib import FULL, figure, molecules

STEPS = (("pent", MARK, r"\mathrm{C_5H_{12}}", ""), ("-2-en-", COUNT, r"\mathrm{C_5H_{10}}", r"\mathrm{-2\,H}"),
         ("4-hydroxy", KINDS["alcohol"].colour, r"\mathrm{C_5H_{10}O}", r"\mathrm{+O}"),
         ("-oic acid", KINDS["acid"].colour, r"\mathrm{C_5H_8O_3}", r"\mathrm{+2\,O,\ -2\,H}"))


@figure("f4-09-check-by-formula", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Four boxes with arrows between them. Pentane is C5H12. The piece -2-en- takes away two H and gives C5H10. The "
            "piece 4-hydroxy adds one O and gives C5H10O. The piece -oic acid adds two O and takes away two H and gives "
            "C5H8O3.")
def check_by_formula(c):
    page(c, FULL, 1.6)
    for k, (words, colour, formula, change) in enumerate(STEPS):
        x = 0.35 + 3.4 * k
        tag(c, x, 2.75, words, 2.5, colour)
        c.text((x + 1.25, 1.9), formula, math=True, size="large")
        if change:
            c.arrow((x - 0.75, 1.9), (x - 0.02, 1.9), color=colour, width=1.2)
            c.text((x - 0.38, 1.3), change, math=True, size="footnotesize", color=colour)
    c.text((6.73, 0.5), STRUT + "count the drawing: 5 C, 8 H and 3 O", color="mutedtext", size="footnotesize")
