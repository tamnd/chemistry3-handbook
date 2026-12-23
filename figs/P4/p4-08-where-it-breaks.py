"""P4, Chapter 8, fig:pas-where-it-breaks. Four bets of the count, what happens when each is lost, and where the repair is told."""

from _p4_08 import BACK, FULL, INK, PASS, SMALL, USED, WAY, card, page, text, tint

from chb.figlib import figure

H = 2.75
ROWS = (("Nobody comes back.", ("friction turns", "some round"), "smaller", USED, "P14"),
        ("Atoms walk, no tunnel.", ("light atoms go", "through the hill"), "larger", WAY, "P14"),
        ("The crowd is in balance.", ("a thin gas,", "or a low pass"), "smaller", USED, "Chapters 9 and 12"),
        ("The map is right.", ("a height is wrong", "by some kJ/mol"), "both ways", BACK, "a better map: P14"))


@figure("p4-08-where-it-breaks", size=(FULL, H), kind="map",
        alt="Four rows with four columns: the bet, what goes wrong, the true constant, the repair. Nobody comes back: friction, smaller, P14. No tunnel: light atoms, larger, P14. The crowd is in "
            "balance: a thin gas or a low pass, smaller, Chapters 9 and 12. The map is right: a wrong height, both ways, P14.")
def bets(c):
    page(c, FULL, H)
    xs = (0.15, 4.35, 7.6, 10.35)
    for x, t in zip(xs, ("the bet", "when it is lost", "true constant", "the repair"), strict=True):
        text(c, x, 6.55, t, INK, "right", gap=0)
    for i, (bet, why, way, k, where) in enumerate(ROWS):
        y = 5.35 - i * 1.5
        card(c, 0.02, y - 0.65, 13.44, y + 0.65, color=k, fill=tint(k, 0.93))
        text(c, xs[0], y, bet, PASS, "right", gap=0, size=SMALL)
        text(c, xs[1], y + 0.22, why[0], INK, "right", gap=0, size=SMALL)
        text(c, xs[1], y - 0.22, why[1], INK, "right", gap=0, size=SMALL)
        text(c, xs[2], y, way, k, "right", gap=0)
        text(c, xs[3], y, where, INK, "right", gap=0, size=SMALL)
