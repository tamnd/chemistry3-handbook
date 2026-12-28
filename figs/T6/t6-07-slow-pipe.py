"""T6, Chapter 7, section 4. Water in a thin pipe at a low speed: the middle runs in front, the wall holds the water back."""

from _t6 import A, TUBE, page, says, tint, words
from _t6_07 import BACK, FULL, figure

H = 2.9


@figure("t6-07-slow-pipe", size=(FULL, H), kind="drawing",
        alt="Two pictures of one pipe. At the start a coloured disc of water fills the pipe from wall to wall. Later the disc has become a long thin bullet: its tip in the middle has moved two lengths, while the mean of the water has moved one, and its edges still stick to the wall. Arrows of different length show the speeds, zero at the wall and twice the mean in the middle.")
def way(c):
    page(c, FULL, H)
    x0, x1, r = 0.6, 13.0, 0.85
    for y, later in ((5.5, False), (2.55, True)):
        for s in (-1, 1):
            c.segment((x0, y + s * r), (x1, y + s * r), color=TUBE, width=2.6)
        L = 4.6 if later else 0
        front = [(1.6 + 0.55 + L * 2 * (1 - (i / 12) ** 2), y + r * i / 12 * 0.97) for i in range(-12, 13)]
        back = [(1.6 + L * 2 * (1 - (i / 12) ** 2), y + r * i / 12 * 0.97) for i in range(12, -13, -1)]
        c.path([*front, *back], closed=True, color=A, width=0.8, fill=tint(A, 0.45), layer=BACK)
        words(c, x0, y + 1.2, "later" if later else "at the start", pos="right")
        if later:
            c.segment((1.6 + L, y - 1.05), (1.6 + L, y + 0.75), width=1.2, dash="dashed")
            words(c, 1.6 + L, y - 1.35, "mean of the water")
            words(c, 1.6 + 2 * L + 0.3, y - 1.35, "tip")
    for i in range(-3, 4):
        u = 2.4 * (1 - (i / 3.5) ** 2)
        c.arrow((7.6, 5.5 + 0.23 * i), (7.6 + u, 5.5 + 0.23 * i), width=1.1)
    c.segment((7.6, 5.5 - r), (7.6, 5.5 + r), width=0.9)
    words(c, 8.8, 6.7, "the speeds")
    says(c, 13.3, 0.3, "model, no mixing between the layers")
