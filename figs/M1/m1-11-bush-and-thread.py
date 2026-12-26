"""M1, Chapter 11, fig:tac-bush-thread. Two polyethylenes: a branched chain, as from high pressure, and a straight one, as from the new catalysts. Drawn, not counted."""

import math

from _m1_11 import CRYSTAL, LOOSE, page, panel, words
from chb.figlib import FULL, figure





@figure("m1-11-bush-and-thread", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Left: chains with many side branches lie loosely with gaps. Right: straight chains without branches lie side by side in close rows.")
def bush_and_thread(c):
    page(c, FULL, 2.7)
    panel(c, 0.15, 0.95, 6.5, 6.1, LOOSE, 0.97)
    panel(c, 6.95, 0.95, 13.3, 6.1, CRYSTAL, 0.97)
    words(c, 0.2, 6.5, "branched", pos="right", colour=LOOSE)
    words(c, 7.0, 6.5, "straight", pos="right", colour=CRYSTAL)
    for y0, s in ((5.0, 0), (3.45, 1), (1.9, 2)):
        main = [(0.65 + 0.42 * k, y0 + 0.2 * math.sin(0.9 * k + s)) for k in range(14)]
        c.path(main, color=LOOSE, width=1.6)
        for j, k in enumerate((2 - (s == 1), 5, 8 + (s == 2), 11)):
            x, y = main[k]
            up = 1 if (j + s) % 2 else -1
            c.path([(x, y), (x + 0.15, y + 0.3 * up), (x + 0.05, y + 0.55 * up)], color=LOOSE, width=1.4)
            if j % 2:
                c.path([(x + 0.15, y + 0.3 * up), (x + 0.42, y + 0.45 * up)], color=LOOSE, width=1.4)
    for k in range(11):
        y = 1.35 + 0.43 * k
        c.path([(7.3 + 0.2 * j, y + (0.09 if j % 2 else -0.09)) for j in range(29)], color=CRYSTAL, width=1.3)
    words(c, 3.3, 0.45, "less dense, softer")
    words(c, 10.1, 0.45, "denser, stiffer")
