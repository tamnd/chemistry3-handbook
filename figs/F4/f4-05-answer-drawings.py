"""F4, Chapter 5, fig:ske-answer-drawings. Five condensed formulas and the model of full balls, as skeletons."""

from _f4_skel import MARK, hexagon, page, ray
from _f4_skel_hand import L, UP, line, put

from chb.figlib import FULL, figure


def cinnamaldehyde(c, p):
    ring = hexagon((p[0] - 0.95, p[1] - 0.2), 0.68)
    at = [*ring, ray(ring[5], 30, L)]
    for deg in (-30, 30, -30):
        at.append(ray(at[-1], deg, L))
    put(c, at, [(k, (k + 1) % 6, *((2, 1) if k % 2 == 1 else ())) for k in range(6)]
        + [(5, 6), (6, 7, 2, 1), (7, 8), (8, 9, 2, 0)], {9: ("O", 0)})


SIX = (line(4, extra=((UP, ()),)), line(5, {0: ("HO", -0.13), 4: ("OH", 0.13)}), line(4, {4: ("O", 0)}, extra=((UP, (2, 0)),)),
       line(4, second=1), line(5, {2: ("NH", 0)}, up=False), cinnamaldehyde)


@figure("f4-05-answer-drawings", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six skeletons. 1: a chain of four carbons with a branch at the second one. 2: HO, three corners, OH. 3: a chain of four carbons with "
            "a double line to O at the second one. 4: a chain of four carbons with a double line in the middle. 5: two carbons, NH, two "
            "carbons. 6: a benzene ring, a chain of three carbons with a double line, and a double line to O at the end.")
def answer_drawings(c):
    page(c, FULL, 1.75)
    for k, draw in enumerate(SIX):
        x, y = (2.0, 6.6, 11.2)[k % 3], 3.2 - 2.05 * (k // 3)
        draw(c, (x, y))
        c.text((x - 2.0, y + 0.65), rf"\strut {k + 1}", color=MARK)
