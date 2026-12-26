"""F7, Chapter 14, fig:flx-chair. Cyclohexane before and after the flip, with the same six hydrogen atoms dark."""

from _f7_14 import TURN, chair, cyclohexane, page

from chb.figlib import FULL, figure


@figure("f7-14-chair-that-flips", size=(FULL, 2.35), kind="molecule-3d",
        alt="Two chairs of six carbon atoms with a double arrow between them. In the first chair six dark hydrogen atoms point up and down along the axis, and six white ones point outward. In the second chair the same dark atoms point outward, and the white ones point up and down.")
def flip(c):
    page(c, FULL, 2.35)
    for x, over, words in ((3.1, False, "dark: along the axis"), (10.35, True, "dark: outward")):
        chair(c, (20, 16, 0.92, (x, 3.35)), over)
        c.text((x, 0.5), words, size="small")
    c.path([(6.15, 3.35), (7.3, 3.35)], arrow="<->", color=TURN, width=2.0)
    c.text((6.73, 3.85), "flip", size="small", color=TURN)
    a, b = cyclohexane(), cyclohexane(True)
    assert all(abs(a[k][2] - a[k - 6][2]) > 1 > 0.6 > abs(b[k][2] - b[k - 6][2]) for k in range(6, 12))
