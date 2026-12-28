"""P8, Introduction, fig:p8-four-parts. The four parts of the volume as four edges, each more crowded than the one before."""

from _p8_00 import PARTS, TITLES
from _p8_12 import EDGE, WATER, grain, page, tint, words
from _p8_ball import cut, pool, surface
from _p8_seats import ball, solid

from chb.figlib import FULL, figure

INK = ("#174F86", "#15803D", "#BE123C", "#4B5563")
SHORT = {1: ["round drops"], 2: ["curved faces"], 3: ["wet or not"], 4: ["one layer"], 5: ["seats"], 6: ["layers"], 7: ["holes"], 8: ["head and tail"], 9: ["packing"],
         10: ["fall and dance"], 11: ["pull and push"], 12: ["guards, foams"], 13: ["creams, gels"]}
assert sorted(SHORT) == sorted(TITLES)
W = 3.33
GRAINS = [(0.42, 0.45), (1.2, 0.3), (2.05, 0.55), (2.85, 0.35), (0.75, 1.05), (1.6, 1.0), (2.5, 1.2), (0.4, 1.7), (1.2, 1.75), (2.05, 1.8), (2.9, 1.85)]


@figure("p8-00-four-parts", size=(FULL, 2.55), kind="map",
        alt="Four boxes from left to right. Part I, Edges, Chapters 1 to 4: a round drop on a line. Part II, Gas on a solid, Chapters 5 to "
            "7: a block with seats, most of them taken, and some molecules on a second layer. Part III, Soap, Chapters 8 and 9: a "
            "layer of soap on water and a ball of soap below it. Part IV, Grains in water, Chapters 10 to 13: eleven grains in water.")
def views(c):
    page(c, FULL, 2.55)
    for k, ((title, chapters), ink) in enumerate(zip(PARTS, INK, strict=True)):
        x = 0.06 + k * (W + 0.03)
        c.rounded_rect(x, 0.08, x + W, 6.4, 0.14, color=ink, width=1.1)
        words(c, x + W / 2, 6.0, "Part " + ("I", "II", "III", "IV")[k], colour=ink)
        words(c, x + W / 2, 5.55, title)
        for i, n in enumerate(chapters):
            y = 2.05 - 0.48 * i
            c.circle((x + 0.45, y), 0.2, fill=ink, color=ink, width=0.5)
            c.text((x + 0.45, y), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
            words(c, x + 0.8, y, SHORT[n], pos="right", gap=0)
        a, b, low = x + 0.2, x + W - 0.2, 2.6
        if k == 0:
            c.circle(((a + b) / 2, 3.98), 0.95, color=EDGE, width=1.6, fill=tint(WATER, 0.7))
        elif k == 1:
            seats = solid(c, a, b, 3.35, 6, r=0.23, depth=0.75)
            for i, m in enumerate(seats):
                if i != 4:
                    ball(c, *m, 0.23)
            for i in (0, 1):
                ball(c, (seats[i][0] + seats[i + 1][0]) / 2, seats[0][1] + 0.4, 0.23)
            for p in ((x + 1.9, 4.75), (x + 2.75, 4.4), (x + 0.7, 5.0)):
                ball(c, *p, 0.23, sits=False)
        elif k == 2:
            pool(c, a, low, b, 4.55)
            surface(c, a, b, 4.55, 11, length=0.5, r=0.11, bend=10)
            cut(c, ((a + b) / 2, 3.45), 11, length=0.42, r=0.11, core=0.08)
        else:
            pool(c, a, low, b, 5.1)
            for px, py in GRAINS:
                grain(c, a - 0.2 + px, low + py, 0.17)
