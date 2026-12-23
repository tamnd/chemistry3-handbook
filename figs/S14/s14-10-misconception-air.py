"""S14, Chapter 10, fig:ice-misconception-air. A white cube and a clear one, and both float."""

from _s14 import MARK, page
from _s14_10 import RHO_0, RHO_ICE, block, glass

from chb.figlib import FULL, figure

AIR = 0.03                                         # a share of air for the white cube, chosen for the drawing
CLEAR = 1 - RHO_ICE / RHO_0
WHITE = 1 - (1 - AIR) * RHO_ICE / RHO_0
assert 0.02 < WHITE - CLEAR < 0.04


@figure("s14-10-misconception-air", size=(FULL, 2.3), kind="drawing",
        alt="Two glasses of water, each with a cube of ice that floats. The left cube is white in the middle, with many small bubbles. The right one is clear. They look out of "
            "the water by nearly the same height.")
def air(c):
    page(c, FULL, 2.3)
    s = 1.8
    for x, share, white, words in ((3.7, WHITE, True, "white: with bubbles of air"), (9.76, CLEAR, False, "clear: no bubbles")):
        glass(c, x, 0.95, 1.9, 4.1, level=3.2, foot=1.75)
        block(c, x, 4.15 + s * (share - 0.5), s, white=white, shine=not white)
        c.text((x, 0.42), words, size="small")
        c.text((x, 5.45), "floats", size="small", color=MARK)
