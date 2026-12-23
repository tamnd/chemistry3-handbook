"""A2, Chapter 4, fig:frg-lab-strips. Twelve squares with two branches, eight cuts, and the list of the detective."""

from _a2_04 import FULL, GREY, LOST, PAPER, figure, page, words

ROW = [(k, 0) for k in range(8)]
UP = [(3, 1), (3, 2), (3, 3)]
DOWN = [(5, -1)]
CUTS = [((k, 0), (k + 1, 0)) for k in range(7)] + [((5, 0), (5, -1))]


def larger(a, b):
    """The number of squares in the larger piece when the line between a and b is cut."""
    whole, seen, todo = {*ROW, *UP, *DOWN}, {a}, [a]
    links = [{p, q} for p, q in zip(ROW, ROW[1:])] + [{ROW[3], UP[0]}, {UP[0], UP[1]}, {UP[1], UP[2]}, {ROW[5], DOWN[0]}]
    while todo:
        p = todo.pop()
        for q in whole - seen:
            if {p, q} in links and {p, q} != {a, b}:
                seen.add(q)
                todo.append(q)
    return max(len(seen), 12 - len(seen))


@figure("a2-04-lab-strips", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A shape of twelve paper squares: a row of eight, a branch of three on the fourth square and a branch of one on the sixth. Eight dashed "
            "lines between squares have the numbers 1 to 8. At the right a table gives the larger piece for each cut, and below it the list "
            "of the detective: 11, 11, 11, 10, 10, 9, 8, 7.")
def strips(c):
    page(c, FULL, 2.8)
    s, x0, y0 = 0.92, 0.75, 2.6
    at = lambda p: (x0 + s * p[0], y0 + s * p[1])
    for p in (*ROW, *UP, *DOWN):
        x, y = at(p)
        c.polygon([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], color=GREY, width=1.0, fill="#FEF3C7")
    found = []
    for n, (p, q) in enumerate(CUTS, 1):
        (xa, ya), (xb, yb) = at(p), at(q)
        x, y = (xa + xb) / 2, (ya + yb) / 2
        if ya == yb:
            c.segment((x, y - 0.68), (x, y + 0.68), color=LOST, width=1.5, dash="densely dashed")
            words(c, x + (0.0 if n not in (3, 4) else (-0.17 if n == 3 else 0.17)), y + 0.88, str(n), colour=LOST)
        else:
            c.segment((x - 0.68, y), (x + 0.68, y), color=LOST, width=1.5, dash="densely dashed")
            words(c, x + 0.9, y - 0.35, str(n), colour=LOST)
        found.append(larger(p, q))
    assert sorted(found, reverse=True) == [11, 11, 11, 10, 10, 9, 8, 7]
    words(c, 9.6, 6.6, "cut", colour=LOST)
    words(c, 11.7, 6.6, "larger piece")
    c.segment((9.0, 6.3), (13.1, 6.3), color=GREY, width=0.8)
    for n, m in enumerate(found, 1):
        words(c, 9.6, 6.45 - 0.46 * n, str(n), colour=LOST)
        words(c, 11.7, 6.45 - 0.46 * n, str(m))
    c.rounded_rect(8.35, 0.35, 13.35, 1.75, 0.12, color=GREY, width=0.9, fill=PAPER)
    words(c, 10.85, 1.35, "the detective gets only")
    words(c, 10.85, 0.8, ", ".join(map(str, sorted(found, reverse=True))))
