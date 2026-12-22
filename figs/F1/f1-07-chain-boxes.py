"""F1, Chapter 7, fig:req-chain-boxes. Three boxes, two arrows, and the rule for the slope of each box."""

from _f1_07 import A, B, C

from chb.figlib import FULL, figure, tint

RULES = (("A", A, r"-k_1[\mathrm{A}]"), ("B", B, r"+k_1[\mathrm{A}]-k_2[\mathrm{B}]"), ("C", C, r"+k_2[\mathrm{B}]"))


@figure("f1-07-chain-boxes", size=(FULL, 1.9), kind="drawing",
        alt="Three boxes A, B and C in a row. An arrow with the rate k1 times A leads from A to B, an arrow with the rate k2 times B from B "
            "to C. Below A stands minus k1 A, below B plus k1 A minus k2 B, below C plus k2 B.")
def chain_boxes(c):
    for i, (name, colour, rule) in enumerate(RULES):
        x = 8.2 * i
        c.path([(x, 2.2), (x + 4.0, 2.2), (x + 4.0, 5.0), (x, 5.0)], closed=True, color=colour, fill=tint(colour, 0.8), width=1.2)
        c.text((x + 2.0, 3.6), name, color=colour, size="large")
        c.label((x + 2.0, 1.1), rule, pos="center")
        c.text((x + 2.0, 0.1), "slope of " + name, color="muted")
    for i, (rate, colour) in enumerate(((r"k_1[\mathrm{A}]", A), (r"k_2[\mathrm{B}]", B))):
        x = 8.2 * i + 4.3
        c.arrow((x, 3.6), (x + 3.6, 3.6), color=colour, width=1.8)
        c.label((x + 1.75, 4.5), rate, pos="center", color=colour)
    c.view(-0.1, 20.6, -0.4, 5.2)
