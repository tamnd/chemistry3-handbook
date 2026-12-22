"""F1, Chapter 13, fig:num-digits-double. How many digits are right after each step, for halving and for tangents."""

import math

from _f1_13 import FROM_3, MINUS, PLUS, ROOT_Q, halve, quad

from chb.figlib import FULL, figure

HALF = [r[2] for r in halve(lambda x: quad(x) < 0, 1.0, 4.0, 6)]      # the interval from 1 to 4 mmol/L
TANGENT = [abs(x - ROOT_Q) for x in FROM_3]
SURE = [1.5 / 2 ** k for k in range(6)]                                # what halving promises after k more guesses
assert [f"{x:.4g}" for x in HALF] == ["2.5", "1.75", "1.375", "1.188", "1.281", "1.328"]
assert [f"{e:.1g}" for e in TANGENT[:5]] == ["2", "0.5", "0.06", "0.001", "8e-07"]
WRONG_T = ("1.7", "0.47", "0.063", "0.0014", r"0.000\,000\,8")
WRONG_H = ("1.5", "0.75", "0.38", "0.19", "0.09")


@figure("f1-13-digits-double", size=(FULL, 2.5), kind="drawing",
        alt="A table with five rows, the start and four steps. Halving: the guess is wrong by at most 1.5, 0.75, 0.38, 0.19 and 0.09, and its bars "
            "grow by the same small piece each time. Tangents: wrong by 1.7, 0.47, 0.063, 0.0014 and 0.0000008, and its bars double.")
def digits_double(c):
    for x, words in ((1.0, "step"), (4.2, "halving"), (12.6, "tangents")):
        c.text((x, 6.6), words, pos="center" if x < 2 else "right", gap=0)
    c.path([(0.1, 6.1), (20.4, 6.1)], width=0.9)
    for i in range(5):
        y = 5.5 - 0.98 * i
        c.text((1.0, y), "start" if i == 0 else str(i), pos="center")
        for x, words, wrong, col in ((3.2, WRONG_H[i], SURE[i], MINUS), (10.4, WRONG_T[i], TANGENT[i], PLUS)):
            assert abs(float(words.replace(r"\,", "")) - wrong) < 0.06 * wrong
            c.label((x, y), words, pos="center", color=col, size="small")
            end = x + 1.6 + 0.92 * max(0.03, math.log10(ROOT_Q / wrong))
            c.polygon([(x + 1.6, y - 0.22), (end, y - 0.22), (end, y + 0.22), (x + 1.6, y + 0.22)], fill=col, color="none", width=0)
        c.path([(0.1, y - 0.49), (20.4, y - 0.49)], width=0.3, color="muted")
    c.view(0, 20.6, 0.8, 7.0)
