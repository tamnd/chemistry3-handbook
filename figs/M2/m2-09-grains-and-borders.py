"""Three faults of different size: a point, a line that comes out of the page, and a border between two grains."""

from _m2_vac import *

S, D = 0.46, 0.2


def ball(c, x, y, ink=BLUE):
    c.circle((x, y), D, fill=tint(ink, 0.72), color=ink, width=0.8)


@figure("m2-09-grains-and-borders", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three flat crystals of equal balls. Left, a point: one ball is missing, a dashed ring, and all around the pattern is right. Middle, a line: the upper half has one column of balls more than the lower half, and the additional column ends in the middle. Right, a border: two crystals meet, and their rows run in different directions.")
def faults(c):
    page(c, FULL, 2.35)
    for x, t, u in ((2.2, "a point", "one place"), (6.8, "a line", "goes on into the page"), (11.4, "a border", "a surface between two grains")):
        words(c, x, 5.6, t)
        words(c, x, 0.3, u, colour="mutedtext")
    for j in range(9):
        for i in range(9):
            x, y = 2.2 + (i - 4) * S, 2.95 + (j - 4) * S
            if (i, j) == (5, 4):
                c.circle((x, y), D, fill="white", color=ROSE, width=1.4, dash="dashed")
            else:
                ball(c, x, y)
    for j in range(9):
        y = (j - 3.5) * S - 0.5 * S + 0.0
        top = y > -0.01
        for k in ([v for v in range(-4, 5)] if top else [v + 0.5 for v in range(-4, 4)]):
            bend = math.atan(k * S / (abs(y) + 0.12)) / math.pi * 0.5
            ball(c, 6.8 + S * (k - bend if top else k + bend), 2.95 + y, ROSE if top and k == 0 else BLUE)
    for side, turn, ink in ((-1, 11, BLUE), (1, -14, TEAL)):
        a = math.radians(turn)
        for i in range(-9, 10):
            for j in range(-9, 10):
                x, y = S * (i * math.cos(a) - j * math.sin(a)) + side * 0.5 * S, S * (i * math.sin(a) + j * math.cos(a))
                if side * x > 0.4 * S and abs(x) < 1.8 and abs(y) < 1.9:
                    ball(c, 11.4 + x, 2.95 + y, ink)
    c.segment((11.4, 0.95), (11.4, 4.95), color=ROSE, width=1.2, dash="dashed")
