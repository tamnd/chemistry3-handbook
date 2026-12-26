"""M1, Chapter 5, fig:flr-three-views-of-chance. A thread, its chains and the curve that counts them."""

from _m1_05 import GREY, ONE, TWO, cut, graph, num, pack, page, panel, sheet, words

from chb.figlib import FULL, figure


@figure("m1-05-three-views-of-chance", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. What you see: a thread on a reel. What you imagine: rows of squares, chains of many lengths. What you write: a graph of the number of chains against the length, a curve that falls from the left end.")
def views(c):
    page(c, FULL, 2.6)
    for x0, title in ((0.15, "what you see"), (4.5, "what you imagine"), (8.85, "what you write")):
        panel(c, x0, 0.25, x0 + 4.15, 5.75)
        words(c, x0 + 2.07, 6.15, title)
    # a reel with thread
    c.rounded_rect(1.05, 1.35, 3.4, 1.65, 0.08, fill="#D6B48A", color="ink", width=1.0)
    c.rounded_rect(1.05, 4.35, 3.4, 4.65, 0.08, fill="#D6B48A", color="ink", width=1.0)
    c.polygon([(1.4, 1.65), (3.05, 1.65), (3.05, 4.35), (1.4, 4.35)], fill="#EAF0F6", color="ink", width=1.0)
    for k in range(17):
        c.segment((1.4, 1.78 + 0.155 * k), (3.05, 1.72 + 0.155 * k), color=GREY, width=0.6)
    c.path([(3.05, 1.72), (3.45, 1.25), (3.0, 0.8), (2.2, 0.75), (1.3, 0.95), (0.6, 0.7)], color=GREY, width=1.2)
    lengths = sorted((n for n in cut(sheet())[0][:26] if n <= 17), reverse=True)
    pack(c, 4.75, 5.4, lengths, 18, 0.2, 0.36, 1.0, colour=ONE, single=TWO)
    f = graph(c, (0, 40), (0, 0.1), (9.4, 1.5, 12.7, 4.9), [0, 20, 40], [], "length", "", grid=False)
    c.path([f(x, num(0.9, x)) for x in range(1, 41)], color=ONE, width=1.8)
    words(c, 9.35, 5.3, "number of chains", pos="right")
