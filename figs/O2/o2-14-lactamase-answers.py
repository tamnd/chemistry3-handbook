"""O2, Chapter 14, fig:ser-lactamase. A serine and penicillin, twice: the enzyme of the wall and a lactamase."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, floor, lines, mark, move, page, panel, penicillin, serine, way, words

from chb.figlib import FULL, figure

H = 3.5


@figure("o2-14-lactamase-answers", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. Above, the enzyme of the wall: penicillin comes to the serine, and after A and L its acyl group hangs on the serine and stays. Below, a lactamase: the same two "
            "states, but a second side chain of the enzyme holds a water molecule beside the ester. After A and L again the serine is free, and a penicillin with an open ring and an acid "
            "group leaves.")
def answers(c):
    page(c, FULL, H)
    b = 0.52
    for y0, name, more in ((4.5, "enzyme of the wall", False), (0.08, "lactamase", True)):
        panel(c, 0.08, y0, 13.38, y0 + 4.3, "muted", 0.985)
        words(c, 0.3, y0 + 3.95, name, ENZYME, "right")
        floor(c, 0.3, 3.7, y0 + 0.75, 0.6)
        serine(c, 1.15, y0 + 1.35, 0.6)
        _, at = penicillin(c, 1.95, y0 + 2.45, b)
        mark(c, at(4), CENTRE, k=0.6, r=0.2)
        way(c, 3.98, y0 + 2.4, 0.75)
        move(c, "A", 4.1, y0 + 2.85, 0.19)
        move(c, "L", 4.55, y0 + 2.85, 0.19)
        floor(c, 4.95, 8.75, y0 + 0.75, 0.6)
        _, at = penicillin(c, 6.42, y0 + 2.2, b, opened="serine")
        mark(c, at(4), CENTRE, k=0.6, r=0.2)
        c.path([at(21), (at(21)[0], y0 + 0.75)], color="ink", width=1.1)
        if not more:
            lines(c, 11.1, y0 + 2.2, ["stays on the serine", "and locks the enzyme"], OUT)
            continue
        q = (5.42, y0 + 0.75)
        c.path([q, (q[0], y0 + 1.2)], color=ENZYME, width=2.4)
        c.path([(q[0] - 0.42, y0 + 1.42), (q[0] - 0.2, y0 + 1.2), (q[0] + 0.2, y0 + 1.2), (q[0] + 0.42, y0 + 1.42)], color=ENZYME, width=2.4)
        words(c, q[0], y0 + 1.6, "$\\mathrm{H_2O}$", IN)
        way(c, 8.95, y0 + 2.4, 0.75)
        move(c, "A", 9.1, y0 + 2.85, 0.19)
        move(c, "L", 9.55, y0 + 2.85, 0.19)
        _, at = penicillin(c, 10.95, y0 + 2.75, b, opened="water", colours={20: IN})
        mark(c, at(4), CENTRE, k=0.6, r=0.2)
        floor(c, 9.95, 13.2, y0 + 0.75, 0.6)
        serine(c, 12.2, y0 + 1.35, 0.6)
        words(c, 11.45, y0 + 0.4, "free again", ENZYME)
