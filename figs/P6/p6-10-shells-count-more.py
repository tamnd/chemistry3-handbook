"""P6, Chapter 10, fig:vir-shells. Two shells of the same thickness, cut open."""

from _p6_10 import FACTOR, FULL, MARK, WAY, cos, page, pi, rect, sin, tint, words

from chb.figlib import figure


@figure("p6-10-shells-count-more", size=(FULL, 2.9), kind="drawing",
        alt="Two bowls, each the lower half of a shell cut open. The second one has twice the radius and the same thickness. "
            "Under them stand one block and four blocks for the room in the shell.")
def fig(c):
    page(c, FULL, 2.9)
    for x, r, n in ((3.1, 1.0, 1), (9.0, 2.0, 4)):
        y, w, k = 4.9, 0.3, 0.3
        out, ins = r + w / 2, r - w / 2
        rim = [(x + out * cos(pi * t / 60), y + k * out * sin(pi * t / 60)) for t in range(120)]
        c.path([(x + out * cos(pi * t / 60), y + out * sin(pi * t / 60)) for t in range(60, 121)] + rim[:60], closed=True, color=FACTOR, width=1.1, fill=tint(FACTOR, 0.62))
        c.path(rim, closed=True, color=FACTOR, width=1.0, fill=tint(FACTOR, 0.35))
        c.path([(x + ins * cos(pi * t / 60), y + k * ins * sin(pi * t / 60)) for t in range(120)], closed=True, color=FACTOR, width=1.0, fill=tint(FACTOR, 0.88))
        c.circle((x, y), 0.12, color=WAY, fill=WAY, layer=MARK)
        c.arrow((x, y), (x + r, y), width=1.0, layer=MARK)
        words(c, x + 0.42 * r, y + (0.55 if n == 1 else 0.24), "$r$" if n == 1 else "$2r$")
        for i in range(n):
            rect(c, x - 0.4 * n + 0.8 * i, 1.35, x - 0.4 * n + 0.8 * i + 0.8, 1.95, color=FACTOR, fill=FACTOR, k=0.6)
        words(c, x, 0.8, "room: 1" if n == 1 else "room: 4")
    words(c, 6.0, 6.0, "same thickness")
