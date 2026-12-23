"""O1, Chapter 5, fig:trn-check-heat. Four rings and four heats of burning for each CH2 group, in another order."""

from _o1_05r import RINGS, page, tint, words, COLD

import math

from chb.figlib import WIDE, figure

H = 1.75
BURN = {n: 393.51 + 285.83 + RINGS[n] / n for n in (3, 4, 5, 6)}
assert [round(v) for v in BURN.values()] == [697, 686, 664, 659]


@figure("o1-05-check-which-ring-gives-heat", size=(WIDE, H), aspect="auto", kind="drawing",
        alt="Four rings with the letters A to D: a hexagon, a triangle, a pentagon and a square. Under them stand four heats in "
            "kilojoules for each mole of CH2, in the order of size: 659, 664, 686 and 697.")
def check_heat(c):
    page(c, WIDE, H)
    for k, (n, a) in enumerate(((6, "A"), (3, "B"), (5, "C"), (4, "D"))):
        x = 1.7 + 2.5 * k
        r = 1.05 / (2 * math.sin(math.pi / n))
        turn = math.pi / 4 if n == 4 else math.pi / 2
        c.polygon([(x + r * math.cos(turn + 2 * math.pi * j / n), 2.65 + r * math.sin(turn + 2 * math.pi * j / n)) for j in range(n)],
                  fill=tint(COLD, 0.9), color="ink", width=1.2)
        words(c, x, 4.05, rf"\textbf{{{a}}}")
    words(c, WIDE * 1.27, 0.95, "heat for one mole of CH\\textsubscript{2}, in kJ:")
    words(c, WIDE * 1.27, 0.4, r"659 \quad 664 \quad 686 \quad 697")
