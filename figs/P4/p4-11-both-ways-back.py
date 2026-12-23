"""P4, Chapter 11, fig:hel-both-ways-back. The new way forward and back: both climbs are lower by the same amount. Invented heights."""

from _p4_11 import BACK, FORWARD, NEW, OLD, WIDE, hills, page

from chb.figlib import figure

A, B, HIGH, LOW = 0, -25, 85, 45
assert (HIGH - A) - (LOW - A) == (HIGH - B) - (LOW - B) == 40


@figure("p4-11-both-ways-back", size=(WIDE, 2.75), kind="energy-profile",
        alt="Energy from A on the left to B on the right, a little lower. A grey hill and a green one stand between them. An arrow on the left "
            "goes from A to the green top and an arrow on the right from B to the green top. A double arrow between the tops says that both "
            "climbs are lower by the same amount.")
def back(c):
    page(c, WIDE, 2.75)
    y = lambda e: 2.0 + 0.047 * e
    c.path([(0.4, 0.55), (10.4, 0.55)], arrow="->", width=0.9)
    c.path([(0.4, 0.55), (0.4, 6.55)], arrow="->", width=0.9)
    c.text((0.55, 6.6), "energy", pos="right", gap=3)
    for top, colour in ((HIGH, OLD), (LOW, NEW)):
        xs, es = hills((A, top, B), (2.6, 5.2, 7.8))
        c.path(list(zip(xs, y(es), strict=True)), color=colour, width=2.0)
    c.path([(0.8, y(A)), (2.6, y(A))], width=2.0)
    c.path([(7.8, y(B)), (10.0, y(B))], width=2.0)
    c.label((1.2, y(A)), "\\mathrm{A}", pos="below", gap=4)
    c.label((9.6, y(B)), "\\mathrm{B}", pos="above", gap=4)
    c.helper((1.8, y(LOW)), (8.9, y(LOW)))
    for x, e, colour, words in ((2.1, A, FORWARD, "forward"), (8.6, B, BACK, "back")):
        c.path([(x, y(e)), (x, y(LOW))], arrow="->", color=colour, width=1.6)
        c.text((x, y(LOW) + 0.1), words, pos="above", gap=2, color=colour)
    c.path([(5.2, y(LOW) + 0.06), (5.2, y(HIGH) - 0.06)], arrow="<->", width=1.0)
    c.text((6.15, y(HIGH) - 0.35), "both climbs are", pos="right", gap=0)
    c.text((6.15, y(HIGH) - 0.8), "lower by this", pos="right", gap=0)
