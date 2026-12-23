"""Q1, Chapter 3, fig:ope-check-clock. The hands of three levels of a box of 1 nm after half a femtosecond: A is level 2, B level 3 and C level 1."""

from _q1_03 import E1, E2, E3, INK, PLANCK, hand, page, text

from chb.figlib import figure

W, H = 4.55, 1.6
TIME = 0.5                                                     # fs
HANDS = {name: -360 * e * TIME / PLANCK for name, e in (("A", E2), ("B", E3), ("C", E1))}
assert {n: round(-a) for n, a in HANDS.items()} == {"A": 65, "B": 147, "C": 16}


@figure("q1-03-check-clock", size=(W, H), kind="drawing",
        alt="Three clocks A, B and C. A dashed line shows that each hand pointed to the right at the start. After half a femtosecond hand A has turned by 65 degrees with the clock, hand B by 147 degrees and hand C by 16 degrees.")
def clocks(c):
    page(c, W, H)
    for i, (name, a) in enumerate(HANDS.items()):
        x = 1.9 + 3.9 * i
        hand(c, x, 2.35, 1.15, a, width=1.8, trail=0)
        text(c, x - 1.45, 3.4, name, INK, size="normalsize")
    text(c, 5.8, 0.55, "dashed: at the start\\qquad full: 0.5 fs later", INK)
