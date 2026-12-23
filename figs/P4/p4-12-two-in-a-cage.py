"""P4, Chapter 12, fig:cro-two-in-a-cage. Three moments of one visit on squared paper: game 11 of interactive/two-in-a-cage."""

from _p4_12 import A_COL, B_COL, FULL, HIDDEN, UNDER, game, math, near, page, partner, squares, touches

from chb.figlib import figure

RUN = game(11007)
MOMENTS = (0, 4, len(RUN) - 1)
S = 0.62


@figure("p4-12-two-in-a-cage", size=(FULL, 2.05), kind="drawing",
        alt="Three pieces of squared paper with two walkers A and B. At the start they stand side by side. After 4 turns they are side by side again, "
            "with short lines for their ways, and 3 of 4 marks below are filled. After 7 turns they are 4 squares apart, and 4 of 7 marks are filled.")
def moments(c):
    page(c, FULL, 2.05)
    assert len(RUN) == 8 and touches(RUN) == 4 and near(RUN[4])
    for k, turn in enumerate(MOMENTS):
        x0, y0 = 0.35 + 4.5 * k, 1.35
        squares(c, x0, y0, 6, 4, S)
        at = lambda p, x0=x0, y0=y0: (x0 + S * (p[0] + 2.5), y0 + S * (p[1] + 1.5))  # noqa: E731
        for who, colour, d in ((0, A_COL, 0.06), (1, B_COL, -0.06)):
            pts = [at(s[who]) for s in RUN[: turn + 1]]
            c.path([(x + d, y + d) for x, y in pts], color=colour, width=1.5, layer=UNDER)
            if turn:
                c.circle((pts[0][0] + d, pts[0][1] + d), 0.06, color=colour, fill=colour, layer=UNDER)
        partner(c, *at(RUN[turn][0]), "A", 0.25)
        partner(c, *at(RUN[turn][1]), "B", 0.25)
        words = ("the start", f"after {turn} turns", f"parted after {turn} turns")[k]
        c.text((x0 + 3 * S, 4.5), words)
        for i in range(1, turn + 1):
            x = x0 + 3 * S + 0.42 * (i - (turn + 1) / 2)
            c.circle((x, 0.75), 0.13, color=HIDDEN, fill=HIDDEN if near(RUN[i]) else "white", width=0.9)
        if turn:
            n = sum(near(s) for s in RUN[1 : turn + 1])
            c.text((x0 + 3 * S, 0.25), f"{n} touches", size="footnotesize", color="muted")
    assert math.isclose(sum(near(s) for s in RUN[1:5]), 3)
