"""S1, Chapter 3, fig:fee-box-steps. The feeling box in five pictures. The grandfather is beside Mai in each one."""

from _s1 import INK, Art, box, hand, page, person, spoon, strip
from _s1_03 import carton, cover

from chb.figlib import FULL, figure

COLOURS = "real"
H, TOP, S = 1.8, 1.35, 0.44


def bubble(c, x, y, w, h):
    a = Art(c)
    a.shape(box(x, y, x + w, y + h, 0.3), "#FFFFFF", INK, 1.2)
    a.shape([(x + 0.3, y + 0.03), (x + 0.75, y + 0.03), (x - 0.1, y - 0.42)], "#FFFFFF", None)
    a.stroke([(x + 0.3, y), (x - 0.1, y - 0.42), (x + 0.75, y)], INK, 1.2, soft=False)


@figure("s1-03-lab-box-steps", size=(FULL, 2 * H), kind="story",
        alt="Five pictures at a table with an open box of cardboard. One: the grandfather lays a wooden spoon into the box, and Mai covers her eyes with her hands. Two: a towel lies over the box, "
            "and one hand of Mai is under it. Three: she points at a card with the word hard. Four: she says her guess, a spoon. Five: the towel has gone, and Mai holds up the spoon. The "
            "grandfather stands beside her in each picture.")
def steps(c):
    page(c, FULL, 2 * H)

    def behind(k, b):
        x, y, x1, _ = b
        n = k if b[1] > 2.54 * H else k + 3
        w = x1 - x
        mx, gx = x + (0.95 if n < 3 else 1.35), x1 - (0.95 if n < 3 else 1.3)
        left, right, mood, look = (((-0.4, 5.05), (0.4, 5.05), "smile", (0, 0)), ((-1.0, 2.4), (2.2, 3.1), "o", (0.2, 1.2)), ((-1.0, 2.4), (1.6, 2.5), "smile", (0.6, -1)),
                                   ((-1.0, 2.4), (1.0, 2.4), "smile", (0.4, 0.8)), ((-1.0, 2.4), (1.75, 3.9), "smile", (1, 0)))[n]
        places.append((n, x, y, w, person(c, "mai", (mx, y + 0.1), S, left=left, right=right, mood=mood, look=look),
                       person(c, "grandfather", (gx, y + 0.1), S, left=((-1.6, 3.2), (-0.95, 2.3), (-0.95, 2.3), (-0.95, 2.3), (-1.3, 2.6))[n], right=(0.95, 2.3), look=(-1, -0.4))))

    places = []
    b = strip(c, 3, FULL, H, y0=2.54 * H, top=TOP, behind=behind) + strip(c, 2, FULL, H, top=TOP, behind=behind, first=4)
    del b
    for n, x, y, w, mai, gf in places:
        a = Art(c, (x + (2.2 if n < 3 else 3.35), y + 0.45), 0.6 if n < 3 else 0.72)
        if n == 2:
            a = Art(c, (x + 3.0, y + 0.5), 0.5)
        carton(a, front=False)
        if n == 0:
            spoon(Art(c, gf.T((-1.6, 3.2))[0] + (0.05, 0.12), 0.34, turn=162), "wood")
            hand(gf, "grandfather", (-1.6, 3.2))
            for q in (-0.4, 0.4):
                for u in (-0.09, 0.03, 0.15):
                    mai.stroke([(q + u, 5.24), (q + u, 5.02)], INK, 0.8, soft=False)
        carton(a, back=False)
        if n in (1, 2, 3):
            cover(a)
        if n == 2:
            k = Art(c)
            k.shape(box(x + 1.0, y + 0.3, x + 2.2, y + 1.0, 0.06), "#FFFFFF", "#5B6472", 1.2)
            k.word((x + 1.6, y + 0.62), "hard", size="Large")
            hand(mai, "mai", (1.6, 2.5))
        if n == 3:
            bubble(c, x + 2.3, y + 3.0, 1.75, 1.3)
            spoon(Art(c, (x + 2.5, y + 3.65), 0.33, turn=-90), "wood")
        if n == 4:
            spoon(Art(c, (x + 2.13, y + 1.35), 0.5), "wood")
            hand(mai, "mai", (1.75, 3.9))
            t = Art(c, (gf.at[0] - 0.55, y + 0.75), 0.6)
            for q in (0.0, 0.3):
                t.made(box(-1.0, q, 1.0, q + 0.32, 0.14), "cloth")
            hand(gf, "grandfather", (-1.3, 2.6))
