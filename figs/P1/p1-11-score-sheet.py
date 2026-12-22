"""P1, Chapter 11, fig:sha-score-sheet. The form for the forecast of the 40 molecules."""

from _p1_11d import FORTY

from chb.figlib import FULL, figure

WORDS = ("groups", "shape", "angle", "polar?")
EDGE = (0, 1.7, 2.45, 3.85, 4.75, 5.6)                     # the lines between the columns
AT_O = ("CH_3OH", "C_2H_5OH", "H_2O_2")


@figure("p1-11-score-sheet", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="An empty form with 40 rows in two halves. Each row has the formula of a molecule and four empty fields: "
            "groups, shape, angle, and polar or not.")
def score_sheet(c):
    order = sorted(range(40), key=lambda i: (i * 17) % 40)  # a fixed order that does not give away the groups
    assert sorted(order) == list(range(40))
    for half in range(2):
        x0 = 6.1 * half
        for j, word in enumerate(WORDS):
            c.text((x0 + (EDGE[j + 1] + EDGE[j + 2]) / 2, 0.5), word, pos="center", color="mutedtext")
        for r in range(20):
            name = FORTY[order[20 * half + r]][0]
            c.label((x0 + 0.08, -r - 0.5), r"\mathrm{" + name + "}" + (r"\ \text{(O)}" if name in AT_O else ""), pos="right", gap=0)
        for r in range(21):
            c.segment((x0, -r), (x0 + EDGE[-1], -r), color="muted", width=0.5 if r % 5 else 0.9)
        for x in EDGE:
            c.segment((x0 + x, 0), (x0 + x, -20), color="muted", width=0.5)
