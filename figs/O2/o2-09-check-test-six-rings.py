"""O2, Chapter 9, fig:bnz-check-rings. Six rings for the four questions."""

from _o2_09 import charge, out, page, sticks, tag

from chb.figlib import FULL, figure

H = 1.35


@figure("o2-09-check-test-six-rings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six rings. A: a ring of six with three double bonds. B: a ring of four with two. C: a ring of eight with four. D: a ring of three with one double bond and a plus charge. "
            "E: a ring of five with two double bonds and a CH2 group. F: a ring of seven with three double bonds and a plus charge.")
def six(c):
    page(c, FULL, H)
    y = 1.35
    data = (("A", 6, (0, 2, 4), 0.72, 90, ""), ("B", 4, (0, 2), 0.95, 135, ""), ("C", 8, (0, 2, 4, 6), 0.62, 112.5, ""), ("D", 3, (1,), 0.95, 90, "+"), ("E", 5, (1, 3), 0.78, 90, "H"),
            ("F", 7, (1, 3, 5), 0.68, 90, "+"))
    for k, (letter, n, d, b, start, more) in enumerate(data):
        x = 1.15 + 2.23 * k
        tag(c, x - 0.75, 3.05, letter)
        p = sticks(c, x, y, n, d, bondlength=b, start=start, width=1.2)
        if more == "+":
            charge(c, p[0][0], p[0][1] + 0.3, "+")
        elif more == "H":
            for t in (38, -38):
                out(c, p[0], (x, y), "H", 0.36, turn=t, room=0.2)
