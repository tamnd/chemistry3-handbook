"""P4, Chapter 15, fig:clo-check-plan. Three plans for one afternoon."""

from _p4_15 import FULL, USED, beaker, card, page, tint

from chb.figlib import figure


@figure("p4-15-check-plan",
        size=(FULL, 2.0),
        aspect="auto",
        kind="drawing",
        alt="Three cards. Plan 1: eight glasses, all with the same mixture. Plan 2: two pairs, the second glass with five times "
        "less peroxide. Plan 3: two pairs, the second glass with 10 percent less peroxide.")
def check_plan(c):
    page(c, FULL, 2.0)
    for x, name, words in (
        (0.1, "plan 1", ("eight times", "the same mixture")),
        (4.6, "plan 2", ("two pairs, five times", "less peroxide")),
        (9.1, "plan 3", ("two pairs, 10 percent", "less peroxide")),
    ):
        card(c, x, 0.2, x + 4.25, 4.85, "muted", "white")
        c.text((x + 2.12, 4.45), name, pos="center")
        n = 4 if name == "plan 1" else 2
        w = 0.7
        for i in range(n):
            for j in range(2):
                pale = 0.45 if n == 4 or j == 0 else (0.9 if name == "plan 2" else 0.5)
                beaker(c, x + 2.12 + (i - (n - 1) / 2) * 0.95, 2.95 - 1.05 * j, w, 0.8, fill=tint(USED, pale))
        for i, t in enumerate(words):
            c.text((x + 2.12, 1.25 - 0.52 * i), t, pos="center")
