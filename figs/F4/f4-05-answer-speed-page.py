"""F4, Chapter 5, fig:ske-answer-speed. The twelve skeletons of the page against the clock."""

from _f4_skel import MARK, hexagon, page, ray
from _f4_skel_hand import UP, line, put

from chb.figlib import FULL, figure


def anisole(c, p):
    ring = hexagon((p[0] - 0.65, p[1]), 0.6)
    at = [*ring, ray(ring[5], 30, 0.62), ray(ray(ring[5], 30, 0.62), -30, 0.62)]
    put(c, at, [(k, (k + 1) % 6, *((2, 1) if k % 2 == 0 else ())) for k in range(6)] + [(5, 6), (6, 7)], {6: ("O", 0)})


TWELVE = (line(3), line(3, {2: ("OH", 0.13)}), line(3, {3: ("OH", 0.13)}, extra=((UP, ()),)),
          line(3, {3: ("O", 0)}, extra=((UP, (2, 0)),)),
          line(3, {2: ("OH", 0.13), 3: ("O", 0)}, extra=((UP, (2, 0)),)), line(3, extra=((60, ()), (120, ()))),
          line(3, second=0), line(3, {1: ("O", 0)}), line(4, {0: ("HO", -0.13), 3: ("OH", 0.13)}), line(3, {1: ("NH", 0)}, up=False),
          line(3, {2: ("NH_2", 0.17), 3: ("O", 0)}, extra=((UP, (2, 0)),)), anisole)


@figure("f4-05-answer-speed-page", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Twelve skeletons in the order of the problem. 1 propane, a corner with two ends. 2 a line, a corner and OH. 3 a corner with two ends "
            "and OH. 4 the same with a double line to O. 5 with a double line to O and OH. 6 a corner with four ends. 7 a double line and an end. "
            "8 O with two ends. 9 HO, two corners, OH. 10 NH with two ends. 11 a double line to O and NH2. 12 a benzene ring with O and an end.")
def answer_speed_page(c):
    page(c, FULL, 2.3)
    for k, draw in enumerate(TWELVE):
        x, y = 1.7 + 3.35 * (k % 4), 4.75 - 1.95 * (k // 4)
        draw(c, (x, y))
        c.text((x - 1.45, y + 0.6), rf"\strut {k + 1}", color=MARK)
