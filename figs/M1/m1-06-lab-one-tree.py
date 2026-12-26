"""M1, Chapter 6, fig:gel-lab-one-tree. The third tree of Part A."""

from _m1_06 import GREY, ONE, WRONG, dot, page, unit, words

from chb.figlib import FULL, figure


@figure("m1-06-lab-one-tree", size=(FULL, 2.6), kind="drawing",
        alt="A dot with three arms and the digits 0, 4 and 5. The 0 leads to a dot with the digits 2 and 0, and both lead on. The four arms of these two dots have the digits 4, 1, 5 and 0, and two of them lead to dots. Short bars close the other arms.")
def lab_one_tree(c):
    page(c, FULL, 2.6)
    read = iter([0, 4, 5, 2, 0, 4, 1, 5, 0])
    level = [((1.6, 3.3), 0)]
    counts = [1]
    for g in range(3):
        nxt = []
        for (p, _) in level:
            n = 3 if g == 0 else 2
            spread = (1.5, 1.7, 1.0)[g]
            for k in range(n):
                q = (p[0] + (3.1, 3.7, 3.7)[g], p[1] + spread * (1 - k) if n == 3 else p[1] + spread * (0.5 - k))
                d = next(read)
                yes = d < 3
                e = q if yes else (p[0] + 0.55 * (q[0] - p[0]), p[1] + 0.55 * (q[1] - p[1]))
                c.segment(p, e, color="ink" if yes else GREY, width=1.6)
                if yes:
                    nxt.append((q, 0))
                else:
                    c.segment((e[0], e[1] - 0.16), (e[0], e[1] + 0.16), color=WRONG, width=2.0)
                t = 0.72 if yes else 1.0
                words(c, p[0] + t * (e[0] - p[0]) + (0 if yes else 0.24), p[1] + t * (e[1] - p[1]) + (0.27 if yes else 0), str(d), ONE if yes else WRONG)
        for p, _ in level:
            unit(c, p, 0.17)
        level = nxt
        counts.append(len(nxt))
    for p, _ in level:
        unit(c, p, 0.17)
    assert counts == [1, 1, 2, 2]
    for g, x in enumerate((1.6, 4.7, 8.4, 12.1)):
        words(c, x, 0.95, f"generation {g + 1}")
        words(c, x, 0.45, f"{counts[g]} dot" + ("s" if counts[g] > 1 else ""), colour="mutedtext")
