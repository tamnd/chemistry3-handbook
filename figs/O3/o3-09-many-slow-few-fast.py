"""O3, Chapter 9, fig:cuh-many-slow-few-fast. Share times speed gives the traffic, four times."""

from _o3_09 import A_INK, B_INK, model, page, rooms, say, tint

from chb.figlib import FULL, figure

ROWS = ((90, 10, 1, 1), (99, 1, 1, 99), (99, 1, 1, 1000), (90, 10, 1, 45))
assert [round(b * q / (a * p), 1) for a, b, p, q in ROWS] == [0.1, 1.0, 10.1, 5.0]


@figure("o3-09-many-slow-few-fast", size=(FULL, 2.55), kind="graph",
        alt="Four rows. In each row a bar for the shares in rooms A and B, then the speeds of the two exits, then a bar for the traffic. "
            "Shares 9 to 1 and equal speeds: A has nine tenths of the traffic. Shares 99 to 1 and speeds 1 to 99: one half each. Shares 99 "
            "to 1 and speeds 1 to 1000: B has ten of eleven parts. Shares 9 to 1 and speeds 1 to 45: B has five of six parts.")
def views(c):
    page(c, FULL, 2.55)
    for x, t in ((2.5, "share in the rooms"), (6.7, "speed of the exits"), (10.9, "traffic")):
        say(c, x, 6.05, t)
    for k, (a, b, p, q) in enumerate(ROWS):
        y = 5.05 - 1.25 * k
        for x0, left in ((0.4, a / (a + b)), (8.8, a * p / (a * p + b * q))):
            w = 4.2
            c.path([(x0, y - 0.28), (x0 + w * left, y - 0.28), (x0 + w * left, y + 0.28), (x0, y + 0.28)], closed=True, color=A_INK, width=0.9, fill=tint(A_INK, 0.55))
            c.path([(x0 + w * left, y - 0.28), (x0 + w, y - 0.28), (x0 + w, y + 0.28), (x0 + w * left, y + 0.28)], closed=True, color=B_INK, width=0.9,
                   fill=tint(B_INK, 0.3))
        say(c, 1.0, y - 0.55, f"A {a}", color=A_INK, size="footnotesize")
        say(c, 4.2, y - 0.55, f"B {b}", color=B_INK, size="footnotesize")
        say(c, 5.1, y, r"$\times$")
        say(c, 6.7, y, f"{p} : {q}")
        say(c, 8.3, y, "$=$")
        g = a * p + b * q
        words = {0: ("9 of 10", "1 of 10"), 1: ("1 of 2", "1 of 2"), 2: ("1 of 11", "10 of 11"), 3: ("1 of 6", "5 of 6")}[k]
        n, whole = words[0].split(" of ")
        assert abs(int(n) / int(whole) - a * p / g) < 0.002
        say(c, 8.8, y - 0.55, words[0], pos="right", color=A_INK, size="footnotesize")
        say(c, 13.0, y - 0.55, words[1], pos="left", color=B_INK, size="footnotesize")
    model(c, 7.2, 0.2)
