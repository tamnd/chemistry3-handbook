"""P4, Chapter 3, fig:hon-summary-fit. Six questions to a fit, and the answers of run 26."""

from _p4_03 import FORWARD, FULL, HIDDEN, card, page, tint

from chb.figlib import figure

ROWS = (("What error has each reading?", "1 mmHg, the same for all"), ("Do the weights fit this error?", "equal for x, c² for ln c"),
        ("What is left over?", "no bow with order one"), ("Did you wait long enough?", "97 percent had reacted"),
        ("Who told you the end?", "the paper, a 17th reading: 331.0"), ("How far apart are the runs?", "5 percent, so ± 0.003"))


@figure("p4-03-summary-fit", size=(FULL, 2.55), kind="graph",
        alt="Six rows with a question to the left and the answer of run 26 to the right. What error has each reading: 1 mmHg, the same for all. Do the "
            "weights fit this error: equal for x, c squared for ln c. What is left over: no bow with order one. Did you wait long enough: 97 percent had "
            "reacted. Who told you the end: the paper, as a 17th reading, and the fit gives 331.0. How far apart are the runs: 5 percent, so plus or minus 0.003.")
def six(c):
    page(c, FULL, 2.55)
    for i, (q, a) in enumerate(ROWS):
        y = 5.35 - 1.05 * i
        card(c, 0.05, y, 6.9, y + 0.85, color=FORWARD, fill=tint(FORWARD, 0.9))
        c.text((0.3, y + 0.42), f"{i + 1}  {q}", pos="right", gap=0)
        c.arrow((6.98, y + 0.42), (7.5, y + 0.42), color="muted", width=1.0)
        card(c, 7.6, y, 13.4, y + 0.85, color=HIDDEN, fill=tint(HIDDEN, 0.93))
        c.text((7.85, y + 0.42), a, pos="right", gap=0)
