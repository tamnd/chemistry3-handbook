"""E1, Chapter 4, fig:sun-problem-cap. Problem: a cap of net, of which one tenth is holes, and ten waves of light."""

from _e1_04 import BLUE, UVB, lines, page, photon, quad, tint

from chb.figlib import FILL, FULL, MAIN, figure


@figure("e1-04-problem-cap-with-holes", size=(FULL, 2.2), kind="drawing",
        alt="Left: a cap with a net in it. Right: the net from the side. Ten waves of light come from above. Nine of them end on cloth, and one passes a hole.")
def cap(c):
    page(c, FULL, 2.2)
    dome = [(1.0, 2.2), (1.05, 3.1), (1.5, 3.95), (2.3, 4.35), (3.1, 3.95), (3.55, 3.1), (3.6, 2.2)]
    c.path(dome, closed=True, color="ink", width=1.3, fill=tint(BLUE, 0.7), layer=FILL)
    c.path([(3.55, 2.2), (5.1, 1.95), (5.15, 2.15), (3.6, 2.6)], closed=True, color="ink", width=1.2, fill=tint(BLUE, 0.45), layer=FILL)
    for y in (2.7, 3.15, 3.6):
        for x in (1.55, 2.05, 2.55, 3.05):
            if not (y == 3.6 and x in (1.55, 3.05)):
                c.circle((x, y), 0.07, color="ink", width=0.6, fill="white", layer=MAIN)
    lines(c, 2.9, 1.1, ("a cap of net",))
    x0, w = 6.6, 0.64
    for k in range(10):
        x = x0 + w * k
        if k != 6:
            quad(c, x, 2.9, x + w, 3.2, fill=tint(BLUE, 0.5), colour=BLUE, layer=FILL)
        photon(c, (x + w / 2, 5.3), (x + w / 2, 1.8 if k == 6 else 3.25), UVB, 0.09, 9 if k == 6 else 5, 1.3)
    c.path([(6.4, 1.55), (13.2, 1.55)], color="#9A6A4B", width=1.6)
    lines(c, 9.8, 1.1, ("the net from the side: one tenth is holes",))
