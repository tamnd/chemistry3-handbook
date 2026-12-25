"""M1, Chapter 2, fig:gnt-problem-three-ends. A molecule with three arms and three red ends."""

from _m1_02 import CHAIN, END, FULL, figure, math, page, tint

N = 9


@figure("m1-02-problem-three-ends", size=(FULL, 1.9), aspect="auto", kind="particles",
        alt="One molecule: three chains of nine beads that start at one common bead. The outer end of each arm is red.")
def star(c):
    page(c, FULL, 1.9)
    x, y = 6.7, 2.25
    for turn, bend in ((175, 3), (5, 3), (35, 0)):
        a, spots = math.radians(turn), [(x, y)]
        for k in range(N):
            b = a + math.radians(bend * (1 if turn < 90 else -1) * k * 1.6) if bend else a
            px, py = spots[-1]
            spots.append((px + 0.42 * math.cos(b), py + 0.42 * math.sin(b) * 0.9))
        c.path(spots, color=CHAIN, width=1.6)
        for k, p in enumerate(spots[1:]):
            last = k == N - 1
            c.circle(p, 0.2 if last else 0.14, n=18, color=END if last else CHAIN, fill=END if last else tint(CHAIN, 0.6), width=0.9)
    c.circle((x, y), 0.17, n=20, color=CHAIN, fill=tint(CHAIN, 0.3), width=1.2)
