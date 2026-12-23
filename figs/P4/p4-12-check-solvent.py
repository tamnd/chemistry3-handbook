"""P4, Chapter 12, fig:cro-check-solvent. Three invented steps: charge forms, vanishes, spreads."""

from _p4_12 import FULL, at_the_pass, before, card, page, way

from chb.figlib import figure


@figure("p4-12-check-solvent", size=(FULL, 2.0), kind="mechanism",
        alt="Three cards with a start above and a pass below. In A a neutral molecule becomes a pair with a part of a plus and a part of a minus charge. In B a plus ion "
            "and a minus ion become a pair with parts of the charges. In C a minus ion and a neutral molecule become a pair in which both carry a part of the minus.")
def three(c):
    page(c, FULL, 2.0)
    for i, (name, which) in enumerate((("A", "forms"), ("B", "vanishes"), ("C", "spreads"))):
        x = 2.3 + 4.43 * i
        card(c, x - 2.05, 0.2, x + 2.05, 4.85)
        c.text((x - 1.7, 4.4), name, size="large")
        before(c, x + 0.35, 3.7, which)
        way(c, (x + 0.35, 3.0), (x + 0.35, 2.2), width=1.3)
        at_the_pass(c, x + 0.35, 1.45, which)
        c.text((x - 1.8, 3.7), "start", pos="right", gap=0, size="footnotesize", color="muted")
        c.text((x - 1.8, 1.45), "pass", pos="right", gap=0, size="footnotesize", color="muted")
