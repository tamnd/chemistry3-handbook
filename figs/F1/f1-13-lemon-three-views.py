"""F1, Chapter 13, fig:num-lemon-three-views. Lemon juice with two moles of sodium for each mole of acid: the glass, the ions, the balance."""

import random

from _f1_13 import C_LEMON, FOURTH, LEMON, MINUS, PLUS, ROOT, charge, forms

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

JUICE = "#E8D36B"
COUNT = (0, 8, 34, 8)                                  # of 50 citrates at pH 5.03; the shares below, rounded
_f = forms(10 ** -LEMON[4])
assert [round(50 * x) for x in _f] == list(COUNT)
assert sum(COUNT) == 50 and sum(j * n for j, n in enumerate(COUNT)) == 100


@figure("f1-13-lemon-three-views", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="Three panels. What you see: a glass of yellow juice without foam and a strip of paper that shows pH 5. What the particles do: 50 "
            "citrate ions, 8 with one charge, 34 with two and 8 with three, among 100 sodium ions. What the symbols say: h plus 0.50 "
            "equals 0.25 times the mean charge, so the mean charge is 2.00 and the pH 5.03.")
def lemon_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(1.65, 1.0), (5.35, 1.0), (5.55, 5.6), (1.45, 5.6)], fill=JUICE, color="none", width=0)
    see.path([(1.2, 8.6), (1.6, 0.9), (5.4, 0.9), (5.8, 8.6)], width=1.3)
    see.polygon([(7.4, 2.0), (8.2, 2.0), (8.2, 8.0), (7.4, 8.0)], fill="#FBFAF4", width=0.8)
    see.polygon([(7.4, 2.0), (8.2, 2.0), (8.2, 3.8), (7.4, 3.8)], fill="#5E9A54", width=0.8)
    see.text((7.8, 1.2), "pH 5", pos="center")
    rng = random.Random(5)
    kinds = [j for j, n in enumerate(COUNT) for _ in range(n)]
    rng.shuffle(kinds)
    do.polygon([(0.4, 1.5), (9.6, 1.5), (9.6, 9.0), (0.4, 9.0)], fill=tint(JUICE, 0.75), width=0.8)
    for k, j in enumerate(kinds):
        x, y = 0.92 + 0.89 * (k % 10), 2.2 + 1.48 * (k // 10)
        do.circle((x, y), 0.3, fill={1: tint(MINUS, 0.75), 2: tint(MINUS, 0.35), 3: FOURTH}[j], color=MINUS, width=0.5)
        do.text((x, y), str(j), pos="center", size="footnotesize", color="white" if j == 3 else "ink")
        for s in (-0.17, 0.17):
            do.circle((x + s, y + 0.62), 0.1, fill=PLUS, color="none", width=0)
    do.text((5, 0.8), "citrate, sodium", pos="center", size="footnotesize")
    symbols.label((5, 8.4), r"h + 0.50 = 0.25\,z", pos="center")
    symbols.label((5, 6.6), r"h = 0.000009", pos="center", color="muted")
    symbols.label((5, 4.9), r"z = 2.00", pos="center", color=MINUS)
    symbols.label((5, 3.2), r"\mathrm{pH} = 5.03", pos="center", color=ROOT)
    assert f"{10 ** -LEMON[4]:.6f}" == "0.000009" and f"{charge(10 ** -LEMON[4]):.2f}" == "2.00" and C_LEMON == 0.25
