"""P4, Chapter 12, fig:cro-check-limit. Four invented constants in water, one of them above the limit."""

from _p4_12 import FULL, KD, card, page

from chb.figlib import figure

CARDS = (("A", 2, 3), ("B", 5, 9), ("C", 6, 11), ("D", 9, 6))


@figure("p4-12-check-limit-in-water", size=(FULL, 1.25), kind="drawing",
        alt="Four cards with a rate constant in litres per mole and second. A has 2 times ten to the third, B has 5 times ten to the ninth, C has 6 times "
            "ten to the eleventh, D has 9 times ten to the sixth.")
def four(c):
    page(c, FULL, 1.25)
    assert [m * 10**n > KD for _, m, n in CARDS] == [False, False, True, False]
    for i, (name, m, n) in enumerate(CARDS):
        x = 1.75 + 3.32 * i
        card(c, x - 1.45, 0.3, x + 1.45, 2.85)
        c.text((x, 2.4), name, size="large")
        c.label((x, 1.5), rf"{m} \times 10^{{{n}}}", pos="center")
        c.label((x, 0.8), r"\mathrm{L\,mol^{-1}\,s^{-1}}", pos="center", size="footnotesize", color="muted")
