"""P4, Chapter 13, fig:jum-check-jump. Three mixtures at rest: which one can be followed after a jump?"""

from _p4_13 import FORMED, FULL, GREY, HIDDEN, USED, card, cell, lines, page

from chb.figlib import figure


@figure("p4-13-check-jump", size=(FULL, 2.45), kind="drawing",
        alt="Three cards with a small cell each. Mixture 1: no heat, C is yellow, half is C. Mixture 2: gives off heat, nothing has a colour or a charge, half is C. Mixture 3: gives off heat, C is yellow, "
            "half is C.")
def check(c):
    page(c, FULL, 2.45)
    rows = ((("heat: none", "ink"), ("colour: C is yellow", "ink"), ("at rest: half is C", "ink")),
            (("heat: gives off some", "ink"), ("colour, charge: none", "ink"), ("at rest: half is C", "ink")),
            (("heat: gives off some", "ink"), ("colour: C is yellow", "ink"), ("at rest: half is C", "ink")))
    for i, row in enumerate(rows):
        x0 = 0.05 + 4.5 * i
        card(c, x0, 0.1, x0 + 4.35, 6.1)
        c.text((x0 + 2.17, 5.7), f"mixture {i + 1}", pos="center", color=HIDDEN)
        cell(c, x0 + 2.17, 3.0, 1.2, 2.1, "#C9A227" if i != 1 else GREY, 0.55 if i != 1 else 0.9)
        lines(c, x0 + 2.17, 2.3, *(w for w, _ in row), step=0.62)
