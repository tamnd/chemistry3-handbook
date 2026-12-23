"""A1, Chapter 1, fig:qst-check-missing. A short report in which one verb is missing."""

from _a1 import STRUT, page

from chb.figlib import FULL, figure

LINES = ("How much iron is in this kind of tablet?", "One tablet was crushed in a mortar.", "The powder was dissolved, and the solution was filtered.",
         "The iron was turned into a red substance.", "The red was measured, and it was compared", "with the red of five known solutions.")


@figure("a1-01-check-missing-verb", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A page. Iron in a tablet. How much iron is in this kind of tablet? One tablet was crushed in a mortar. The powder was dissolved, and the solution "
            "was filtered. The iron was turned into a red substance. The red was measured, and it was compared with the red of five known solutions. "
            "Result: 14.2 plus or minus 0.3 milligrams of iron in a tablet.")
def missing(c):
    page(c, FULL, 2.0)
    c.polygon([(2.2, 0.1), (11.2, 0.1), (11.2, 4.5), (10.7, 4.98), (2.2, 4.98)], fill="#FFFEF7", color="muted", width=0.9)
    c.path([(10.7, 4.98), (10.7, 4.5), (11.2, 4.5)], color="muted", width=0.9)
    c.text((2.6, 4.6), STRUT + "\\textbf{Iron in a tablet}", pos="right")
    for i, t in enumerate(LINES):
        c.text((2.6, 4.0 - 0.5 * i), STRUT + t, pos="right")
    c.segment((2.6, 1.05), (10.8, 1.05), color="light", width=0.7)
    c.text((2.6, 0.62), STRUT + "Result: $14.2 \\pm 0.3$ mg of iron in a tablet", pos="right", color="#1D4ED8")
