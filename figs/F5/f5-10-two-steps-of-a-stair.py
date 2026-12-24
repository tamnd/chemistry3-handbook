"""F5, Chapter 10: two levels, a way down that is always open, and a way up that is open now and then."""

from _f5_10 import LOWER, STRUT, UPPER, page, says

from chb.figlib import FULL, figure


@figure("f5-10-two-steps-of-a-stair", size=(FULL, 2.1), kind="energy-profile",
        alt="Two level lines, the upper one short and high, the lower one below it, with the gap Delta E between them. A thick arrow goes down and is marked "
            "always. A thin dashed arrow goes up and is marked sometimes. A filled dot, the molecule, sits on the lower level.")
def stair(c):
    page(c, FULL, 2.1)
    c.arrow((0.8, 0.45), (0.8, 5.0), color="ink", width=0.9)
    c.text((1.0, 4.95), STRUT + "energy", pos="right", gap=0)
    c.segment((2.2, 1.1), (9.6, 1.1), color=LOWER, width=2.8)
    c.segment((2.2, 3.9), (9.6, 3.9), color=UPPER, width=2.8)
    c.text((9.8, 1.1), STRUT + "lower level", pos="right", gap=0, color=LOWER)
    c.text((9.8, 3.9), STRUT + "upper level", pos="right", gap=0, color=UPPER)
    c.arrow((4.0, 3.75), (4.0, 1.25), color="ink", width=2.8)
    says(c, 4.25, 2.5, "always", size="")
    c.arrow((6.6, 1.25), (6.6, 3.75), color="ink", width=1.2, dash="dashed")
    says(c, 6.85, 2.5, "sometimes", size="")
    c.circle((2.9, 1.34), 0.2, n=36, color="ink", width=0.7, fill=LOWER)
    c.arrow((11.0, 2.5), (11.0, 3.65), color="muted", width=0.9)
    c.arrow((11.0, 2.5), (11.0, 1.35), color="muted", width=0.9)
    c.label((11.2, 2.5), r"\Delta E", pos="right", gap=0)
