"""F4, Chapter 1, fig:nam-two-cups. Vinegar runs over two white powders in two open glasses, and both foam."""

from _f4_names import COUNT, cup, heap, page, tint

from chb.figlib import WIDE, figure


@figure("f4-01-two-cups-of-soda", size=(WIDE, 2.25), aspect="auto", kind="drawing",
        alt="Two open glasses with vinegar and a high white foam. In front of the left one lies a heap of baking soda, in front "
            "of the right one a heap of washing soda. The two heaps look the same, and so do the two foams.")
def two_cups_of_soda(c):
    page(c, WIDE, 2.25)
    for x, words in ((2.9, "baking soda"), (8.1, "washing soda")):
        cup(c, x - 0.75, 1.1, 2.1, 3.4, level=0.42, foam=1.25)
        heap(c, x + 1.45, 1.1, 1.7, 0.75)
        c.text((x + 0.2, 0.55), r"\strut " + words)
    c.text((5.4, 5.25), r"\strut the same vinegar, and a spoon of a powder called ``soda''", color="mutedtext")
