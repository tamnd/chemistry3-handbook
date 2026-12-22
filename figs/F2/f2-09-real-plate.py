"""F2, Chapter 9, fig:tlc-real-plate. A real plate under the lamp, with a scale from the start line to the front."""

from _f2_09 import page

from chb.figlib import WIDE, figure, photo
from chb.figlib.tikz import MARK

# read from the pixels of the file by a program: the start line and the front in lane G, and the middles of its three spots
START, FRONT, SPOTS = 1511, 358, ((664, "0.73"), (1024, "0.42"), (1150, "0.31"))
LANES = ((198, "S"), (326, "E"), (450, "S+E"), (583, "G"))
assert all(f"{(START - y) / (START - FRONT):.2f}" == words for y, words in SPOTS)


@figure("f2-09-real-plate", size=(WIDE, 3.5), kind="photograph",
        alt="Photograph of a green glowing plate with four lanes and pencil lines for the start and the front. Lane S has one spot, lane E two spots higher up. The third lane and lane G have three spots each, at 0.73, 0.42 and 0.31 of the way in lane G.")
def real_plate(c):
    page(c, WIDE, 3.5)
    img = photo.read("photos/tlc-under-uv")
    q = photo.show(c, img, 3.5, at=(2.6, 8.3))
    x = q.p((772, 0))[0] + 0.35

    def y(v):
        return q.p((0, START - v * (START - FRONT)))[1]

    c.segment((x, y(0)), (x, y(1)), width=0.9, layer=MARK)
    for i in range(11):
        c.segment((x, y(i / 10)), (x + (0.2 if i % 5 == 0 else 0.11), y(i / 10)), width=0.8, layer=MARK)
    for v, words in ((0, "0, start line"), (1, "1, front")):
        c.text((x + 0.28, y(v)), words, pos="right", gap=0, size="footnotesize")
    for py, words in SPOTS:
        a, b = q.p((640, py)), (x + 0.75, q.p((0, py))[1])
        c.segment(a, b, color="white", width=1.8, layer=MARK)
        c.segment(a, b, width=0.6, layer=MARK)
        c.text((b[0] + 0.05, b[1]), words, pos="right", gap=0, size="footnotesize")
    for px, name in LANES:
        c.text((q.p((px, 0))[0], 8.58), name, gap=0, size="footnotesize")
    c.text((2.4, 8.58), "lanes", pos="left", gap=0, size="footnotesize")
