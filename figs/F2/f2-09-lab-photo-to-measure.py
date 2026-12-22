"""F2, Chapter 9, fig:tlc-lab-photo. The photograph of the plate, large, to be measured with a ruler."""

from _f2_09 import page

from chb.figlib import WIDE, figure, photo
from chb.figlib.tikz import MARK


@figure("f2-09-lab-photo-to-measure", size=(WIDE, 3.6), kind="photograph",
        alt="The photograph of the green glowing plate, large. The words above it name the right one of four lanes, lane G. Its three spots have the names a, b and c from the top down. The front is a pencil line near the top, and the start line is one near the bottom.")
def photo_to_measure(c):
    page(c, WIDE, 3.6)
    img = photo.read("photos/tlc-under-uv")
    q = photo.show(c, img, 3.6, at=(2.9, 8.45))
    x = q.p((772, 0))[0]
    c.text((q.p((583, 0))[0], 8.78), "lane G", gap=0, size="footnotesize")
    for py, words in ((358, "front"), (664, "a"), (1024, "b"), (1150, "c"), (1511, "start line")):
        y = q.p((0, py))[1]
        c.segment((x + 0.06, y), (x + 0.4, y), color="muted", width=0.7, layer=MARK)
        c.text((x + 0.5, y), words, pos="right", gap=0, size="footnotesize")
