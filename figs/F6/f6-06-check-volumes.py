"""F6, Chapter 6, fig:atw-check-volumes. Two volumes of carbonic oxide and one of oxygen make two of carbonic acid, 3 particles in each volume."""

from _f6_06 import ATOM, GREY, INK, STONE, figure, page, say, tint


SPOTS = ((0.42, 1.2), (1.2, 0.95), (0.62, 0.42))


def jar(c, x, y, colour, wide):
    c.rounded_rect(x, y, x + 1.65, y + 1.65, 0.08, color=INK, width=1.1, fill="#FBFCFD")
    for u, v in SPOTS:
        c.circle((x + u, y + v), 0.21 if wide else 0.17, n=36, color=colour, fill=tint(colour, 0.6), width=1.1)


@figure("f6-06-check-volumes", size=(4.5, 1.3), aspect="auto", kind="particles",
        alt="Two boxes of carbonic oxide with three particles each, plus one box of oxygen with three particles, an arrow, and two "
            "boxes of carbonic acid with three particles each.")
def check_volumes(c):
    page(c, 4.5, 1.3)
    y = 0.95
    for x, colour, wide in ((0.1, ATOM["C"], 0), (1.85, ATOM["C"], 0), (4.3, ATOM["O"], 0), (7.75, STONE, 1), (9.5, STONE, 1)):
        jar(c, x, y, colour, wide)
    say(c, 3.9, y + 0.8, "+", size="large")
    c.arrow((6.3, y + 0.8), (7.4, y + 0.8), color=INK, width=1.7)
    for x, words in ((1.8, "carbonic oxide"), (5.12, "oxygen"), (9.45, "carbonic acid")):
        say(c, x, 0.45, words, color=GREY)
