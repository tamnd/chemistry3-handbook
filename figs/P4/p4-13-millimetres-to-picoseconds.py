"""P4, Chapter 13, fig:jum-millimetres-to-picoseconds. Ways of light and their times."""

from _p4_13 import FULL, HIDDEN, LIGHT, page, tint

from chb.figlib import figure

ROWS = (("0.3 µm", "1 fs", "less than a bacterium"), ("0.3 mm", "1 ps", "three sheets of paper"), ("30 cm", "1 ns", "a long ruler"), ("300 m", "1 µs", "four minutes on foot"),
        ("300 km", "1 ms", "three hours by car"))
_m = (3e-7, 3e-4, 0.3, 300, 3e5)
assert [round(m / 3.0e8 / 10.0 ** e, 9) for m, e in zip(_m, (-15, -12, -9, -6, -3), strict=True)] == [1] * 5


@figure("p4-13-millimetres-to-picoseconds", size=(FULL, 2.6), kind="drawing",
        alt="Five rows with a way of light, its time and a thing of this length. 0.3 micrometres is 1 femtosecond. 0.3 millimetres is 1 picosecond, three sheets of paper. 30 centimetres is 1 nanosecond. 300 metres is 1 "
            "microsecond. 300 kilometres is 1 millisecond.")
def table(c):
    page(c, FULL, 2.6)
    for x, words in ((2.0, "light goes"), (6.6, "in"), (10.2, "as long as")):
        c.text((x, 6.2), words, pos="center", color="muted")
    for i, (way_, time, like) in enumerate(ROWS):
        y = 5.35 - 1.12 * i
        main = i == 1
        c.rounded_rect(0.3, y - 0.42, 13.1, y + 0.42, 0.12, color=HIDDEN if main else "light", fill=tint(HIDDEN if main else LIGHT, 0.88), width=1.4 if main else 0.6)
        c.text((2.0, y), way_, pos="center")
        c.path([(3.4, y), (5.6, y)], color=LIGHT, width=1.8, arrow="->")
        c.text((6.6, y), time, pos="center", color=HIDDEN)
        c.text((10.2, y), like, pos="center")
