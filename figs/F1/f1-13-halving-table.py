"""F1, Chapter 13, fig:num-halving-table. Six guesses for ethanoic acid: the two charges as numbers and as bars."""

import math

from _f1_13 import MINUS, PLUS, halve, minus_acetic, over

from chb.figlib import FULL, figure

ROWS = halve(lambda p: over(10 ** -p) > 0, 1, 7, 6)
WANT = (("0.00010", "0.01481"), ("0.00316", "0.00055"), ("0.00056", "0.00300"), ("0.00133", "0.00129"),
        ("0.00087", "0.00197"), ("0.00107", "0.00159"))


@figure("f1-13-halving-table", size=(FULL, 2.5), kind="drawing",
        alt="A table with six guesses of the pH: 4, 2.5, 3.25, 2.875, 3.0625 and 2.9688. For each guess it gives the plus and the minus "
            "charge as numbers and as two bars, and the longer bar decides whether the guess is too high or too low.")
def halving_table(c):
    for x, words, side in ((1.7, "guess", "center"), (4.6, "plus, mol/L", "center"), (7.6, "minus, mol/L", "center"),
                           (17.9, "so the guess is", "right")):
        c.text((x, 6.6), words, pos=side, gap=0)
    c.path([(0.2, 6.1), (21.0, 6.1)], width=0.9)
    for i, (_lo, _hi, p, up) in enumerate(ROWS):
        y = 5.5 - 0.98 * i
        plus, minus = 10 ** -p, minus_acetic(10 ** -p)
        assert (f"{plus:.5f}", f"{minus:.5f}") == WANT[i] and up == (plus > minus)
        c.text((1.7, y), ("%.4f" % p).rstrip("0").rstrip("."), pos="center")
        c.text((4.6, y), WANT[i][0], pos="center", color=PLUS)
        c.text((7.6, y), WANT[i][1], pos="center", color=MINUS)
        for value, colour, dy in ((plus, PLUS, 0.17), (minus, MINUS, -0.17)):
            end = 9.4 + 3.3 * math.log10(value / 5e-5)
            c.polygon([(9.4, y + dy - 0.14), (end, y + dy - 0.14), (end, y + dy + 0.14), (9.4, y + dy + 0.14)], fill=colour, color="none", width=0)
        c.text((17.9, y), "too low" if up else "too high", pos="right", gap=0, color=PLUS if up else MINUS)
        c.path([(0.2, y - 0.49), (21.0, y - 0.49)], width=0.3, color="muted")
    c.view(0, 21.2, 0.0, 7.0)
