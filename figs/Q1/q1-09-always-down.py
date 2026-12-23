"""Q1, Chapter 9, fig:nud-always-down. Neighbours push a level away from themselves."""

from _q1_09 import GAIN, GREY, INK, KINETIC, MOST, level, page, text

from chb.figlib import figure

H = 2.7


@figure("q1-09-always-down", size=(MOST, H), kind="energy-profile",
        alt="Two ladders of four levels. Left, the lowest level is marked: three arrows from the levels above point down at it, the one from the nearest is the thickest, and the level has moved down. Right, the second level is marked: "
            "an arrow from below points up and two arrows from above point down.")
def down(c):
    page(c, MOST, H)
    ys = (1.5, 3.0, 4.5, 5.9)
    for x0, mark, words in ((0.6, 0, "the lowest level"), (6.9, 1, "a level in the middle")):
        for k, y in enumerate(ys):
            level(c, x0, x0 + 4.6, y, INK if k == mark else GREY, 2.6 if k == mark else 1.6, "solid")
        for i, k in enumerate(q for q in range(4) if q != mark):
            x = x0 + 0.9 + 1.4 * i
            up = k < mark
            wide = 3.2 / abs(ys[k] - ys[mark])
            tip = ys[mark] + (-0.12 if up else 0.12)
            c.arrow((x, ys[k] + (0.08 if up else -0.08)), (x, tip), color=KINETIC if up else GAIN, width=wide)
        if mark == 0:
            level(c, x0, x0 + 4.6, ys[0] - 0.4, GAIN, 1.6, "dashed")
        text(c, x0 + 2.3, 0.45, words)
