"""Q1, Chapter 1, fig:col-error-push. The wrong push from the nucleus, and the pull with the price of the room."""

from _q1 import KINETIC, POTENTIAL, STRUT, page
from _q1_01 import electron, nucleus

from chb.figlib import FULL, figure


@figure("q1-01-error-repelled-by-the-nucleus", size=(FULL, 2.4), kind="drawing", aspect="auto",
        alt="Left, crossed out: a nucleus and an electron with an arrow that pushes it away. Right, with a tick: a nucleus and an "
            "electron with an arrow that pulls it in, and under it three rooms that get smaller with bars of the price that get "
            "higher.")
def push(c):
    page(c, FULL, 2.4)
    y = 4.75
    for x, colour in ((1.4, KINETIC), (8.2, POTENTIAL)):
        nucleus(c, (x, y), 0.26)
        electron(c, (x + 2.2, y), 0.18)
    c.segment((3.85, y), (5.1, y), color=KINETIC, width=2.0, arrow="->")
    c.text((4.45, y + 0.15), "a push?", pos="above", gap=2, color=KINETIC)
    c.segment((10.15, y), (8.85, y), color=POTENTIAL, width=2.0, arrow="->")
    c.text((9.5, y + 0.15), "the pull", pos="above", gap=2, color=POTENTIAL)
    for x, r, e in ((8.0, 0.85, 0.105), (10.3, 0.6, 0.21), (12.1, 0.3, 0.84)):
        c.circle((x, 2.75), r, color="ink", width=0.8, dash="dashed")
        c.polygon([(x + r + 0.1, 1.95), (x + r + 0.35, 1.95), (x + r + 0.35, 1.95 + 1.9 * e), (x + r + 0.1, 1.95 + 1.9 * e)], fill=KINETIC, color=None)
    for x, word, good in ((3.6, "a second force: nobody found one", False), (10.0, "one pull, and a price for room", True)):
        c.text((x, 0.75), STRUT + word, pos="center")
        s, m = 0.2, x - 3.0
        if good:
            c.path([(m - s, 0.75), (m - 0.05, 0.75 - s), (m + s * 1.2, 0.75 + s)], color=POTENTIAL, width=2.2)
        else:
            for k in (1, -1):
                c.segment((m - s, 0.75 - k * s), (m + s, 0.75 + k * s), color=KINETIC, width=2.2)
