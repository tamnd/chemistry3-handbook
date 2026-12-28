"""T3, Chapter 1, fig:www-check-which-question. Four invented cases, each with one question that nobody asked."""

from _t3 import MASS, page, says, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-check-which-question", size=(FULL, 2.7), kind="drawing",
        alt="Four cards. A tank stays hot all night, and nobody needs it until the morning. A glue sets, and 5 kg of solvent go "
            "into the air of the hall. The coating of a tent is found in rivers thirty years later. Of 100 kg of raw material 12 kg"
            " are in the medicine.")
def views(c):
    page(c, FULL, 2.7)
    cards = [["A tank stays hot all night.", "Nobody needs it before the morning."], ["A glue dries, and 5 kg of solvent", "go into the air of the hall."], ["The coating of old tents is found", "in rivers, thirty years later."],
             ["100 kg of raw material go in.", "12 kg are in the medicine."]]
    for i, t in enumerate(cards):
        x, y = 3.4 + 6.65 * (i % 2), 4.9 - 2.65 * (i // 2)
        c.rounded_rect(x - 3.15, y - 1.1, x + 3.15, y + 1.15, 0.15, color=MASS, width=1.0, fill=tint(MASS, 0.93))
        c.circle((x - 2.75, y + 0.72), 0.24, fill="#FFFFFF", color="ink", width=0.9)
        words(c, x - 2.75, y + 0.72, "abcd"[i])
        words(c, x, y - 0.12, t)
    says(c, 13.2, 0.45, "invented")
