"""S14, Chapter 12, fig:des-card-of-an-unknown. One data card, and what each line takes away."""

from _s14_12 import KINDS, PAPER, badge, page

from chb.figlib import FULL, figure

LINES = (("melts at", "801 °C", ("ionic", "metallic", "giant"), "not small molecules"), ("dry solid", "no current", ("ionic", "giant"), "not a metal"),
         ("in water", "dissolves", ("ionic",), "not a giant"), ("melt", "conducts", ("ionic",), "fits: ions that walk"))


@figure("s14-12-card-of-an-unknown", size=(FULL, 1.95), kind="drawing",
        alt="A data card with the name Unknown X and four lines: melts at 801 degrees, the dry solid lets no current through, it dissolves in water, the melt conducts. Beside each "
            "line stand the signs of the structures that are left: three, then two, then one, and the last line fits it.")
def card(c):
    page(c, FULL, 1.95)
    c.rounded_rect(0.1, 0.15, 5.6, 4.8, 0.12, color="ink", width=1.0, fill=PAPER)
    c.text((0.4, 4.35), r"\strut \textbf{Unknown X}", pos="right", gap=0)
    c.text((6.0, 4.35), r"\strut what is left", pos="right", gap=0, color="mutedtext")
    for k, (what, value, left, word) in enumerate(LINES):
        y = 3.5 - 0.92 * k
        c.segment((0.3, y + 0.45), (5.4, y + 0.45), color="muted", width=0.5)
        c.text((0.4, y), r"\strut " + what, pos="right", gap=0)
        c.text((5.3, y), r"\strut " + value, pos="left", gap=0)
        for j, kind in enumerate(KINDS):
            x = 6.35 + 0.78 * j
            if kind in left:
                badge(c, x, y, kind)
            else:
                c.segment((x - 0.12, y), (x + 0.12, y), color="muted", width=0.8)
        c.text((9.2, y), r"\strut " + word, pos="right", gap=0, size="footnotesize")
