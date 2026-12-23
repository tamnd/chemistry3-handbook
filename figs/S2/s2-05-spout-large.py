"""S2, Chapter 5, fig:stm-spout-large. The spout of the kettle, the clear gap, the white cloud, and then nothing that can be seen.

The moving figure way-of-the-steam has the same places: one unit there is 1/40 cm, and y goes down."""

from _s2 import INK, TABLE, Art, box, ground, page
from _s2_steam import DRIFT, kettle, ring, whitecloud

from chb.figlib import FULL, figure

COLOURS = "real"
KETTLE_AT, SIZE = (2.35, 1.0), 1.55
CLOUD_AT, CLOUD = (7.15, 5.0), 1.18
RINGS = ((6.12, 4.72, 0.72, (6.35, 3.2), "steam"), (8.65, 5.5, 1.5, (10.0, 3.2), "white cloud"), (12.1, 6.2, 0.8, (12.0, 4.75), "air"))


@figure("s2-05-spout-large", size=(FULL, 3.0), kind="drawing",
        alt="A large kettle. Ring one lies on the gap at the end of the spout, where nothing can be seen, and its word is steam. Ring two lies on the white "
            "cloud after the gap, and its word is white cloud. Ring three lies after the end of the cloud, where nothing can be seen, and its word is air.")
def spout_large(c):
    page(c, FULL, 3.0)
    ground(c, 0.05, 0.05, 13.41, 7.57, floor=1.35, under=TABLE)
    kettle(Art(c, KETTLE_AT, SIZE))
    whitecloud(Art(c, CLOUD_AT, CLOUD), DRIFT)
    for x, y, r, t, words in RINGS:
        ring(c, (x, y), r)
        d = ((t[0] - x) ** 2 + (t[1] - y) ** 2) ** 0.5
        Art(c).stroke([(x + (t[0] - x) * r / d, y + (t[1] - y) * r / d), t], INK, 1.4, soft=False)
        w = max(0.155 * len(words) + 0.3, 1.25)        # room for the longer words of a translation
        Art(c).shape(box(t[0] - w, t[1] - 0.34, t[0] + w, t[1] + 0.34, 0.14), "#FFFFFF", "#C9B99C", 1.0)
        Art(c).word(t, words, color=INK)

