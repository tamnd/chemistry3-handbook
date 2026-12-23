"""A1, Chapter 4, fig:spc-ladder. Four steps, one for each form, and the factor from one to the next at pH 5."""

from _a1_04 import CIT, CITRIC, GREY, RIM, STRUT, form, page

from chb.figlib import FULL, figure

RUNG = [10 ** (5 - k) for k in CITRIC]
TERM = [1.0]
for r in RUNG:
    TERM.append(TERM[-1] * r)
assert [round(r, 4) for r in RUNG] == [74.4732, 1.7338, 0.0402] and round(sum(TERM), 1) == 209.8
NAME = ("1", "74.5", "129", "5.19")
FACTOR = (r"$K_1/h = 74.5$", r"$K_2/h = 1.73$", r"$K_3/h = 0.040$")


@figure("a1-04-ladder-of-terms", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four steps that climb to the right. The first carries the whole citric acid with the term 1. Arrows lead up: times 74.5 gives 74.5 for the second form, "
            "times 1.73 gives 129 for the third, times 0.040 gives 5.19 for the last.")
def ladder(c):
    page(c, FULL, 1.95)
    w = 3.1
    for k in range(4):
        x, y = 0.25 + 3.32 * k, 0.7 + 0.95 * k
        c.polygon([(x, 0.35), (x + w, 0.35), (x + w, y), (x, y)], fill="#EEF1F5", color=GREY, width=0.8)
        form(c, x + 0.45, y + 0.42, k, 0.24)
        c.text((x + 0.8, y + 0.42), STRUT + CIT[k], pos="right")
        c.text((x + w - 0.12, y + 0.42), STRUT + NAME[k], pos="left", size="large", color=RIM)
        if k < 3:
            a, b = (x + 1.6, y + 0.95), (x + 3.35, y + 1.55)
            c.path([a, (a[0], b[1]), b], color="#B45309", width=1.3)
            c.arrow((b[0] - 0.3, b[1]), b, color="#B45309", width=1.3)
            c.text((x + 1.5, y + 1.55), STRUT + r"$\times$ " + FACTOR[k], pos="left" if k else "above", color="#B45309")
