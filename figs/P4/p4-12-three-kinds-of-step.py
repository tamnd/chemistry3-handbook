"""P4, Chapter 12, fig:cro-three-steps. Charge forms, spreads or vanishes between the start and the pass."""

from _p4_12 import BACK, FORWARD, FULL, at_the_pass, before, card, lines, page, way

from chb.figlib import figure

ROWS = (("charge forms", "forms", ("much faster in", "a polar solvent"), FORWARD), ("charge spreads", "spreads", ("a little slower in", "a polar solvent"), BACK),
        ("charge vanishes", "vanishes", ("much slower in", "a polar solvent"), BACK))


@figure("p4-12-three-kinds-of-step", size=(FULL, 2.9), kind="mechanism",
        alt="Three rows, each with a start, an arrow and a pass. First, a molecule without charge becomes a pair with a part of a plus and a part of a minus charge. "
            "Second, a minus ion and a neutral molecule become a pair in which both carry a part of the minus charge. Third, a plus ion and a minus ion become a pair "
            "with only parts of the charges. On the right stands what a polar solvent does.")
def three(c):
    page(c, FULL, 2.9)
    for x, words in ((4.65, "start"), (8.05, "pass")):
        c.text((x, 7.0), words, color="muted")
    for i, (name, which, words, colour) in enumerate(ROWS):
        y = 5.7 - 2.2 * i
        card(c, 0.1, y - 1.0, 13.3, y + 1.0)
        c.text((0.35, y), name, pos="right", gap=0)
        before(c, 4.65, y, which)
        way(c, (5.95, y), (6.9, y), width=1.3)
        at_the_pass(c, 8.05, y, which)
        lines(c, 9.75, y + 0.21, *words, pos="right", color=colour)
