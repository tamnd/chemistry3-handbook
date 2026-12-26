"""O2, Chapter 14, fig:ser-three-views. A thread of wool, long chains side by side, and one short piece of a chain."""

from _o2_14 import CENTRE, chain, goes, mark, math, np, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-14-three-views-peptide", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields from left to right. Left: a twisted thread of wool with a few loose hairs. Middle: six long wavy lines side by side, the chains. Right: a short piece of one "
            "chain as a chemist draws it, four units in a zigzag of N, C and C, with C=O groups and side chains R to both sides, and dots at both ends.")
def three(c):
    page(c, FULL, H)
    for x0, x1, name in ((0.05, 2.75, "a thread"), (3.45, 5.95, "long chains"), (6.65, 13.4, "a piece of one chain")):
        panel(c, x0, 0.7, x1, H * 2.54 - 0.1, k=0.97)
        words(c, (x0 + x1) / 2, 0.3, name)
    t = np.linspace(0, 1, 160)
    for k in range(3):                                                       # three strands that run round each other
        y = 1.0 + 5.2 * t
        x = 1.4 + 0.27 * np.sin(2 * math.pi * (3.2 * t + k / 3)) + 0.1 * np.sin(2.2 * math.pi * t)
        c.path(np.stack([x, y], axis=1), color="#A16207", width=6.0)
        c.path(np.stack([x, y], axis=1), color=tint("#A16207", 0.72), width=4.4)
    for y, s in ((1.9, 1), (3.3, -1), (4.4, 1), (5.4, -1)):
        u = np.linspace(0, 1, 20)
        c.path(np.stack([1.4 + s * (0.3 + 0.55 * u), y + 0.35 * np.sin(2.4 * u)], axis=1), color="#A16207", width=0.7)
    for k in range(6):
        y = 1.0 + 5.2 * t
        x = 3.85 + 0.34 * k + 0.1 * np.sin(2 * math.pi * 9 * t + 0.5 * k)
        c.path(np.stack([x, y], axis=1), color=CENTRE if k == 3 else "muted", width=1.6 if k == 3 else 1.1)
    for a, b in ((2.8, 3.4), (6.0, 6.6)):
        goes(c, (a, 3.6), (b, 3.6), width=1.2)
    d, at = chain(c, "RRR", 7.3, 3.6, 0.62)
    for k in (1, 2, 3):
        mark(c, at(10 * k + 3), CENTRE, 0.2, 0.65)
