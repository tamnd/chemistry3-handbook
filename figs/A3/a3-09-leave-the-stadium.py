"""A3, Chapter 9, fig:clm-stadium. A crowd at the gate and after a kilometre."""

from _a3_09 import FIRST, GREY, SECOND, box, field, np, page, tint, words
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-leave-the-stadium", size=(FULL, H), kind="drawing",
        alt="Two pictures of a road. At the gate forty people stand close together. After a kilometre the same forty people form a long line, and "
            "some of them stand at a kiosk beside the road.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(5)


    def person(x, y, ink=FIRST):
        c.circle((x, y + 0.3), 0.075, fill=ink, color=ink, width=0.5)
        c.segment((x, y + 0.2), (x, y - 0.02), color=ink, width=2.0)


    for y, name in ((4.5, "at the gate"), (1.0, "after a kilometre")):
        field(c, 0.3, y - 0.35, 13.2, y + 1.15, tint(GREY, 0.88))
        c.segment((0.3, y - 0.35), (13.2, y - 0.35), color=GREY, width=0.9)
        c.segment((0.3, y + 1.15), (13.2, y + 1.15), color=GREY, width=0.9)
        words(c, 0.4, y + 1.65, name, pos="right")
    box(c, 0.45, 4.35, 0.95, 5.5, "ink", 0.6)
    for k in range(40):
        person(1.3 + 0.2 * (k % 14) + 0.1 * (k // 14 % 2), 5.15 - 0.45 * (k // 14))
    c.arrow((4.5, 4.9), (6.2, 4.9), color="ink", width=1.3)
    words(c, 6.4, 4.9, "all of them walk at about one speed", pos="right")
    xs = np.clip(rng.normal(8.6, 1.75, 36), 4.0, 12.9)
    for k, x in enumerate(np.sort(xs)):
        person(x, 0.8 + 0.45 * (k % 3))
    box(c, 3.4, 2.4, 5.4, 3.1, SECOND, 0.8)
    words(c, 4.4, 2.75, "kiosk", SECOND)
    for k in range(4):
        person(3.75 + 0.42 * k, 1.8, SECOND)
    words(c, 5.6, 2.75, "a stop here, a stop there", "mutedtext", "right")
