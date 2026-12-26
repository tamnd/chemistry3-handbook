"""P6, Chapter 9, fig:lef-lab-sheet. The empty sheet of the lab with the letters of its lines, and one good way as an example."""

from _p6_09 import FULL, GREY, MARK, SMALL, STORE, WAY, draw_sheet, good, page, words
from chb.figlib import figure


def points(c, x0, y0, a):
    for n, (i, j) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1)), 1):
        c.circle((x0 + a * j, y0 - a * i), 0.27, color="ink", fill="white", width=1.2, layer=MARK)
        c.text((x0 + a * j, y0 - a * i), str(n), pos="center", tick=True)


@figure("p6-09-lab-sheet-of-arrows", size=(FULL, 2.95), kind="drawing",
        alt="Left: four points, 1 and 2 above, 3 and 4 below, with empty lines. A joins 1 and 2, B leaves 2 on the right and comes in at 1 "
            "on the left, C joins 3 and 4, D goes from 4 over the edge to 3, E joins 1 and 3, F goes from 3 over the lower edge to 1, G "
            "joins 2 and 4, H goes from 4 over the edge to 2. Right: the same sheet with all level arrows to the right and all upright "
            "arrows down.")
def f(c):
    page(c, FULL, 2.95)
    a, s, y0 = 2.1, 1.3, 5.0
    for x0, title in ((2.2, "your sheet"), (9.1, "the way RRRR DDDD")):
        words(c, x0 + a / 2, 7.05, title, color=STORE)
        if x0 < 5:
            for i in range(2):
                y, x = y0 - a * i, x0 + a * i
                c.segment((x0, y), (x0 + a, y), width=1.2)
                c.segment((x, y0), (x, y0 - a), width=1.2)
                for p, q in (((x0 + a, y), (x0 + a + s, y)), ((x0 - s, y), (x0, y)), ((x, y0 - a), (x, y0 - a - s)), ((x, y0 + s), (x, y0))):
                    c.segment(p, q, color=GREY, width=1.2)
                words(c, x0 + a / 2, y + 0.3, "AC"[i])
                words(c, x0 + a + s - 0.2, y + 0.3, "BD"[i])
                words(c, x0 - s + 0.2, y + 0.3, "BD"[i], color=GREY)
                words(c, x + 0.27, y0 - a / 2, "EG"[i])
                words(c, x + 0.27, y0 - a - s + 0.25, "FH"[i])
                words(c, x + 0.27, y0 + s - 0.2, "FH"[i], color=GREY)
        else:
            sheet = ((True, True), (True, True)), ((True, True), (True, True))
            assert good(*sheet)
            draw_sheet(c, x0, y0, *sheet, a, stub=s / a, r=0.19, color=WAY, width=1.6)
        points(c, x0, y0, a)
    words(c, 6.73, 0.3, "A grey letter stands where its line comes in again at the opposite edge.", size=SMALL, color=GREY)
