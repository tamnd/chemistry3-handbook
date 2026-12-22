"""P2, Chapter 6, fig:fas-problem-before-and-after. The answer to a problem: the third mixture 10 s before and after the
switch, with one sign for 0.1 mmol/L."""

from _p2_06 import C3, M3, RATE3, cells, iodide, iodine, vitamin

from chb.figlib import FULL, figure

SIGN, AWAY = 1e-4, 10                                  # mol/L for one sign, s before and after the switch
MADE = RATE3 * AWAY / SIGN                             # iodine molecules made in 10 s, in signs
ALL_C, ALL_I = C3 / SIGN, M3 / SIGN
BEFORE = {"vitamin": round(MADE), "used": round(ALL_C - MADE), "iodide": round(ALL_I), "iodine": 0}
AFTER = {"vitamin": 0, "used": round(ALL_C), "iodide": round(ALL_I - 2 * MADE), "iodine": round(MADE)}
assert BEFORE == {"vitamin": 3, "used": 30, "iodide": 69, "iodine": 0}
assert AFTER == {"vitamin": 0, "used": 33, "iodide": 63, "iodine": 3}


def used(c, p, **kw):
    vitamin(c, p, used=True, **kw)


@figure("p2-06-problem-before-and-after", size=(FULL, 2.6), kind="particles",
        alt="Two boxes. Ten seconds before the switch: 69 iodide ions, 3 molecules of vitamin C and 30 that are used. "
            "Ten seconds after it: 63 iodide ions, 3 iodine molecules and 33 used molecules of vitamin C.")
def problem_before_and_after(c):
    for x, words, now, seed in ((0.2, "10 s before", BEFORE, 4), (14.2, "10 s after", AFTER, 7)):
        c.path([(x, 0), (x + 13, 0), (x + 13, 9), (x, 9)], closed=True, color="muted", width=0.7)
        c.text((x + 6.5, 9.7), words)
        signs = [iodine] * now["iodine"] + [vitamin] * now["vitamin"] + [used] * now["used"] + [iodide] * now["iodide"]
        for p, sign in zip(cells(x + 0.15, 0.15, x + 12.85, 8.85, 13, 8, seed), signs, strict=False):
            sign(c, p, r=0.18 if sign is iodide else 0.24 if sign is iodine else 0.32)
    for x, sign, words in ((1.6, iodide, "iodide"), (7.6, iodine, "iodine"), (13.4, vitamin, "vitamin C"),
                           (20.0, used, "vitamin C, used")):
        sign(c, (x, -1.2))
        c.text((x + 0.55, -1.2), words, pos="right")
    c.view(0, 27.4, -1.9, 10.2)
