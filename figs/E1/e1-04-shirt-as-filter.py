"""E1, Chapter 4, fig:sun-shirt. Cloth stops light with its threads and passes it through its holes: close, open and worn weave."""

from _e1_04 import BLUE, UVB, lines, page, photon, tint

from chb.figlib import FILL, FULL, MAIN, figure


@figure("e1-04-shirt-as-filter", size=(FULL, 2.4), kind="drawing",
        alt="Three pieces of cloth from the side, each a row of threads in section with light from above. The close weave has no gaps, and no wave passes. The open weave has gaps, and three of six waves pass. "
            "In the worn cloth the threads are thin, and two of six waves pass.")
def cloth(c):
    page(c, FULL, 2.4)
    w = 3.9
    for k, (n, r, through, words) in enumerate(((13, 0.15, (), ("a close weave:", "no gaps")), (7, 0.15, (1, 3, 5), ("an open weave:", "light runs between the threads")), (13, 0.1, (2, 4), ("worn and washed often:", "thin threads, new gaps")))):
        x0 = 0.35 + 4.5 * k
        step = w / (n - 1)
        for j in range(n):
            c.circle((x0 + step * j, 3.3), r, color=BLUE, width=0.8, fill=tint(BLUE, 0.6), layer=MAIN)
        gaps = [x0 + step * (j + 0.5) for j in range(n - 1)]
        for i in range(6):
            x = gaps[i] if n == 7 else gaps[2 * i]
            if n == 7 and i not in through:
                x = x0 + step * i + (0 if i else 0.0)
            elif n == 13 and i not in through:
                x = x0 + step * 2 * i
            photon(c, (x, 5.4), (x, 1.75 if i in through else 3.3 + r + 0.05), UVB, 0.08, 9 if i in through else 5, 1.2)
        lines(c, x0 + w / 2, 1.0, words)
    c.path([(0.1, 1.5), (13.4, 1.5)], color="#9A6A4B", width=1.4, layer=FILL)
