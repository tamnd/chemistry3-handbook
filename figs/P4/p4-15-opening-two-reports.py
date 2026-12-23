"""P4, Chapter 15, fig:clo-opening. Two reports with two laws, and one glass between them."""

from _p4_15 import BLUE, FULL, IOD, NEW, OLD, PER, beaker, card, page, tint

from chb.figlib import figure


@figure("p4-15-opening-two-reports",
        size=(FULL, 2.35),
        aspect="auto",
        kind="drawing",
        alt="Two cards with a glass of blue liquid between them. Left, the report of 2019: the rate is k times iodide squared, with"
        " no peroxide in it; with half the peroxide the time stays. Right, the report of 2025: the rate is k times iodide times"
        " peroxide; with half the peroxide the time doubles.")
def opening_two_reports(c):
    page(c, FULL, 2.35)
    for x, year, law, note, then, col, bar in (
        (0.15, "2019", "r = k\\,[" + IOD + "]^2", "no peroxide in the law", "the time stays", OLD, 1),
        (9.0, "2025", "r = k\\,[" + IOD + "]\\,[" + PER + "]", "the peroxide counts in full", "the time doubles", NEW, 2),
    ):
        card(c, x, 0.25, x + 4.3, 5.75, col, tint(col, 0.95), width=0.9)
        c.text((x + 2.15, 5.3), "report of " + year, color=col)
        c.label((x + 2.15, 4.55), law, pos="center")
        c.text((x + 2.15, 3.85), note, color="muted")
        c.segment((x + 0.3, 3.45), (x + 4.0, 3.45), color="light", width=0.6)
        c.text((x + 2.15, 3.05), "with half the peroxide", color="muted")
        for y, k, w in ((2.4, 1, "before"), (1.8, bar, "then")):
            c.text((x + 1.45, y), w, pos="left", gap=0)
            c.path(
                [(x + 1.6, y - 0.16), (x + 1.6 + 1.15 * k, y - 0.16), (x + 1.6 + 1.15 * k, y + 0.16), (x + 1.6, y + 0.16)],
                closed=True,
                color=col,
                width=0.7,
                fill=tint(col, 0.6),
            )
        c.text((x + 2.15, 0.85), then, color=col)
    beaker(c, 6.73, 1.6, 2.1, 2.3, fill=tint(BLUE, 0.25))
    c.text((6.73, 4.6), "your glass", pos="center")
    c.text((6.73, 1.05), "Which one?", pos="center")
