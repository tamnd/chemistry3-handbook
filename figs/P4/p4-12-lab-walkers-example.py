"""P4, Chapter 12, fig:cro-lab-example. Twenty games by the rules of the lab, sorted by the number of touches. Fixed seeds."""

from _p4_12 import FULL, HIDDEN, game, page, tint, touches

from chb.figlib import figure

GAMES = [game(1000 * k + 7) for k in range(1, 21)]
W, H = 0.62, 0.5


@figure("p4-12-lab-walkers-example", size=(FULL, 2.2), kind="graph",
        alt="Twenty boxes in columns, one box for each game, with its number of turns. Seven games have no touch, five have one, four have two, two have three, one has "
            "four and one has six.")
def example(c):
    page(c, FULL, 2.2)
    counts = [touches(g) for g in GAMES]
    assert [counts.count(n) for n in range(7)] == [7, 5, 4, 2, 1, 0, 1] and sum(counts) == 29
    x0, y0 = 1.3, 1.15
    c.segment((x0 - 0.5, y0), (x0 + 6 * 1.05 + 0.6, y0), width=0.9)
    for n in range(7):
        x = x0 + 1.05 * n
        c.label((x, y0 - 0.3), str(n), pos="center")
        for j, g in enumerate(sorted((g for g, k in zip(GAMES, counts, strict=True) if k == n), key=len)):
            y = y0 + 0.05 + H * j
            c.polygon([(x - W / 2, y), (x + W / 2, y), (x + W / 2, y + H - 0.06), (x - W / 2, y + H - 0.06)], color=HIDDEN, fill=tint(HIDDEN, 0.8), width=0.8)
            c.label((x, y + H / 2 - 0.03), str(len(g) - 1), pos="center", size="footnotesize")
    c.text((x0 + 3.15, 0.35), "touches in a game")
    for y, words in ((4.3, "one box is one game,"), (3.88, "with its number of turns"), (2.9, "29 touches in 20 games:"), (2.48, "1.45 in the mean")):
        c.text((8.5, y), words, pos="right", gap=0, color="muted" if y > 3.5 else HIDDEN)
