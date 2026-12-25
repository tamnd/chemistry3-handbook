"""F6, Chapter 13, fig:nmt-look-first. A tangle of long chains; one of them has a colour."""

from _f6_13 import FULL, INK, MARK, chain, figure, page, smooth, wander

FRAME = (0.3, 0.3, 13.15, 6.05)
SEED = 58


@figure("f6-13-look-here-first", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="A box full of about twenty long brown threads that run over and under each other in all directions. One of them is violet and has a dot at each end. It crosses the whole box and turns many times.")
def look(c):
    page(c, FULL, 2.5)
    for k in range(24):
        x, y = 0.25 + 1.62 * (k % 6), 0.25 + 0.95 * (k // 6)
        chain(c, smooth(wander(100 + k, (x, y, x + 4.85, y + 3.0), 62, 0.24)), "#C9A98C", 1.3, 0)
    way = smooth(wander(SEED, FRAME, 150, 0.25, 1.3))
    chain(c, way, "white", 5.0, 0)
    chain(c, way, MARK, 2.2, 0)
    for q in (way[0], way[-1]):
        c.circle(q, 0.13, color=INK, fill=MARK, width=1.0)
