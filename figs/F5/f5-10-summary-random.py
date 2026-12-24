"""F5, Chapter 10, the summary: from the seed to an answer that a stranger can check."""

from _f5_10 import CHOSEN, FINE, GOOD, STRUT, page

from chb.figlib import FULL, figure

BOXES = (("seed", "10", ("Can I run the", "same row again?")), ("trials", "1600 points", ("How many were", "there?")),
         ("mean", "3.17", ("What came", "out?")), ("scatter", r"$\pm$ 0.04", ("How far may I", "trust it?")))


@figure("f5-10-summary-random", size=(FULL, 1.95), kind="drawing",
        alt="Four boxes in a row, joined by arrows. Seed, 10: can I run the same row again? Trials, 1600 points: how many were there? Mean, 3.17: what came out? "
            "Scatter, plus or minus 0.04: how far may I trust it? The questions stand under the boxes.")
def chain(c):
    page(c, FULL, 1.95)
    for i, (name, value, ask) in enumerate(BOXES):
        x = 0.1 + 3.42 * i
        c.rounded_rect(x, 2.5, x + 2.8, 4.75, 0.25, color=CHOSEN, width=1.4, fill="#EEF2FF")
        c.text((x + 1.4, 4.2), STRUT + rf"\textbf{{{name}}}", color=CHOSEN)
        c.text((x + 1.4, 3.2), STRUT + value)
        if i < 3:
            c.arrow((x + 2.88, 3.62), (x + 3.34, 3.62), color="ink", width=1.5)
        c.segment((x + 1.4, 2.4), (x + 1.4, 1.85), color=GOOD, width=1.0)
        for k, line in enumerate(ask):
            c.text((x + 1.4, 1.45 - 0.45 * k), STRUT + line, size=FINE, color=GOOD)
