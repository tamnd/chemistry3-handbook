"""S2, Back matter, fig:s2-words. Twelve words with a picture for each."""

from _s2_00 import fit, grid, small
from _s2_04 import cup
from _s2_steam import DRIFT, SPOUT, kettle, ring, whitecloud
from _s2_11 import way

from chb.figlib import FULL, figure

COLOURS = "real"


def steam(a):
    """A kettle and its white cloud, with a gap that is wide enough for a ring."""
    kettle(a)
    whitecloud(a.sub((SPOUT[0] + 1.3, SPOUT[1] + 0.65), 0.7), DRIFT[:7])


@figure("s2-99-words", size=(FULL, 3.6), kind="drawing",
        alt="Twelve cards with a word on each. Puddle, a pool of water. Evaporate, dashed arrows go up from a small pool. Melt, a block of ice in "
            "its water. Freeze, a cup with ice that stands over the line. Iceberg, a mountain of ice with its large part under water. Steam, a "
            "kettle with a white cloud, and a red ring lies round the clear gap between its spout and the cloud. Cloud. Condense, a cold can with drops. Dew, blades of grass with drops. "
            "Crystal, a plate of ice with six corners. Snowflake, a star with six arms. Water cycle, the Earth in a ring of arrows.")
def words(c):
    words = ("puddle", "evaporate", "melt", "freeze", "iceberg", "steam", "cloud", "condense", "dew", "crystal", "snowflake", "water cycle")
    for (x0, y0, x1, y1), w in zip(grid(c, 12, 4, 3.6, words=words), words, strict=True):
        b = (x0 + 0.35, y0 + 0.85, x1 - 0.35, y1 - 0.2)
        if w == "freeze":
            fit(c, b, lambda a: cup(a, 1.45, True, 1.3))
        elif w == "steam":
            a = fit(c, b, steam)
            ring(c, a.T([(SPOUT[0] + 0.42, SPOUT[1] + 0.3)])[0], 0.5 * a.s, width=2.4)
        else:
            small(c, b, w.replace("water ", ""))
