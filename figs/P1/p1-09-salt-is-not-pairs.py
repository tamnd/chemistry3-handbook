"""P1, Chapter 9, fig:bon-salt-is-not-pairs. What X-rays would find in a heap of NaCl molecules, and what they find in salt."""

from _p1_09 import GAS_PAIR, MARK, NEAR, PUSH, anion, cation

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them
assert round(GAS_PAIR) == 236 and round(NEAR) == 282
A = GAS_PAIR / NEAR                     # the pair, in units of the distance in the crystal
WIDE = 2 * 1.16                         # the wrong heap is a drawing: only the 236 pm in it is a measured number


@figure("p1-09-salt-is-not-pairs", size=(FULL, 2.45), panels=2, kind="particles",
        alt="Left, a heap of molecules: each sodium stands close to one chlorine, 236 picometres, and farther from the "
            "next one. Right, the crystal: rows of ions at equal distances, 282 picometres to the right and 282 upwards.")
def salt_is_not_pairs(a, b):
    for c in (a, b):
        c.view(-0.75, 4.35, -0.75, 3.05)
    for y in range(3):
        for k in range(2):
            x = WIDE * k + (0.35 if y % 2 else 0)
            a.segment((x, 1.15 * y), (x + A, 1.15 * y), width=1.6)
            for put, at in ((cation, x), (anion, x + A)) if y % 2 == 0 else ((anion, x), (cation, x + A)):
                put(a, at, 1.15 * y, r=0.22 if put is cation else 0.32, show="none")
    for y in range(3):
        for x in range(4):
            put = anion if (x + y) % 2 else cation
            put(b, 1.16 * x + 0.1, 1.15 * y, r=0.32 if put is anion else 0.22, show="none")
    a.arrow((0, -0.5), (A, -0.5), both=True, color=MARK, width=1.0)
    a.text((A / 2, -0.52), "236 pm", pos="below", color=MARK, gap=3)
    a.arrow((A, -0.5), (WIDE, -0.5), both=True, color=PUSH, width=1.0)
    a.text(((A + WIDE) / 2, -0.52), "longer", pos="below", color=PUSH, gap=3)
    b.arrow((0.1, -0.5), (1.26, -0.5), both=True, color=MARK, width=1.0)
    b.text((0.68, -0.52), "282 pm", pos="below", color=MARK, gap=3)
    b.arrow((1.26, -0.5), (2.42, -0.5), both=True, color=MARK, width=1.0)
    b.text((1.84, -0.52), "282 pm", pos="below", color=MARK, gap=3)
    b.arrow((4.02, 0), (4.02, 1.15), both=True, color=MARK, width=1.0)
    b.text((4.05, 0.57), "282 pm", pos="right", color=MARK, gap=2)
    a.caption = "a heap of molecules: two distances"
    b.caption = "the crystal: one distance"
