"""M3, Chapter 13. Three faces of a broken bar."""

from _m3 import CRACK, MARK, page, says, words
from _m3_13 import face, gaps

from chb.figlib import FULL, figure


@figure("m3-13-faces-of-a-break", size=(FULL, 2.7), kind="drawing",
        alt="Three round broken faces. The first, too much at once, is rough all over. The second, too often, has a smooth dark "
            "part with curves that begins at a red point at the lower edge, and a rough rest above. The third, too long and too "
            "hot, shows grains with dark gaps between them.")
def views(c):
    page(c, FULL, 2.7)
    for x, t, u in ((2.35, "too much at once", ["rough all over"]), (6.73, "too often", ["smooth with curves,", "then a rough rest"]), (11.1, "too long, too hot", ["grains apart,", "gaps between them"])):
        words(c, x, 6.45, rf"\textbf{{{t}}}")
        words(c, x, 1.2 if len(u) == 2 else 1.4, u)
    face(c, 2.35, 4.0, 1.9, depth=0, seed=2)
    face(c, 6.73, 4.0, 1.9, start=-80, depth=1.25, rings=6, seed=3)
    gaps(c, 11.1, 4.0, 1.9)
    c.path([(8.45, 1.95), (7.2, 2.07)], arrow="->", color=CRACK, width=1.2, layer=MARK)
    words(c, 8.5, 1.95, "start", pos="right", colour=CRACK, gap=1)
    says(c, 13.2, 0.3, "drawn")
