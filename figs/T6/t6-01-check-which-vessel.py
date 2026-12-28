"""T6, Chapter 1, section 1, check question. Six things of daily life."""

from _t6 import GREY, page, panel, rect, tint, words
from _t6_01 import FULL, figure, person

COLOURS = "real"
H = 3.0
WATER = "#3B82B5"


@figure("t6-01-check-which-vessel", size=(FULL, H), kind="drawing",
        alt="Six small cards with a letter. A: a bucket under a running tap, full to the rim, with water that runs over. B: a jar of milk with yogurt in it, closed with a cloth. C: buns on a belt that goes through a long oven. D: a room full of people with an open door in and a door out. E: a queue at a till. F: a washing machine.")
def way(c):
    page(c, FULL, H)
    names = ("A: bucket that runs over", "B: milk that turns to yogurt", "C: buns in a tunnel oven", "D: a busy party", "E: a queue at a till", "F: a washing machine")
    for k, name in enumerate(names):
        x, y = 0.1 + 4.45 * (k % 3), 3.85 - 3.75 * (k // 3)
        panel(c, x, y, x + 4.35, y + 3.65, name)
        m = x + 2.17
        if k == 0:
            c.path([(m - 0.7, y + 1.75), (m - 0.5, y + 0.35), (m + 0.5, y + 0.35), (m + 0.7, y + 1.75)], closed=True, color=GREY, width=1.8, fill=tint(WATER, 0.55))
            c.path([(m - 1.2, y + 2.65), (m - 0.1, y + 2.65), (m - 0.1, y + 2.4)], color=GREY, width=5)
            c.segment((m - 0.1, y + 2.35), (m - 0.1, y + 1.75), color=tint(WATER, 0.2), width=4)
            for s in (-1, 1):
                c.path([(m + s * 0.72, y + 1.75), (m + s * 0.85, y + 1.6), (m + s * 0.8, y + 0.45)], color=tint(WATER, 0.2), width=2.4)
        if k == 1:
            c.rounded_rect(m - 0.6, y + 0.4, m + 0.6, y + 2.0, 0.15, color=GREY, width=1.6, fill="#ffffff")
            rect(c, m - 0.6, y + 0.55, m + 0.6, y + 1.7, colour=None, width=0, fill="#FBF3DF")
            c.path([(m - 0.85, y + 1.8), (m - 0.68, y + 2.2), (m + 0.68, y + 2.2), (m + 0.85, y + 1.8)], closed=True, color="#B45309", width=1.0, fill=tint("#B45309", 0.7))
        if k == 2:
            rect(c, m - 1.1, y + 0.95, m + 1.1, y + 2.4, colour=GREY, width=1.8, fill=tint(GREY, 0.7))
            c.segment((m - 1.9, y + 0.85), (m + 1.9, y + 0.85), color="ink", width=2.2)
            for i, s in enumerate((-1.6, -0.8, 0, 0.8, 1.6)):
                c.path([(m + s - 0.26, y + 0.95), (m + s - 0.2, y + 1.22), (m + s, y + 1.32), (m + s + 0.2, y + 1.22), (m + s + 0.26, y + 0.95)], closed=True, color="#7A4A17", width=1.0, fill=tint("#B8691C", 0.75 - 0.17 * i))
            c.arrow((m - 0.6, y + 0.55), (m + 0.6, y + 0.55), width=1.2)
        if k == 3:
            rect(c, m - 1.2, y + 0.4, m + 1.2, y + 2.5, colour=GREY, width=1.8, fill="#ffffff")
            for yy, s in ((1.75, -1), (0.6, 1)):
                rect(c, m + s * 1.2 - 0.06, y + yy, m + s * 1.2 + 0.06, y + yy + 0.55, colour=None, width=0, fill="#ffffff")
                c.arrow((m + s * 1.2 - 0.4, y + yy + 0.27), (m + s * 1.2 + 0.4, y + yy + 0.27), width=1.2)
            for i, (a, b) in enumerate(((-0.65, 0.55), (-0.15, 1.35), (0.4, 1.5), (0.15, 0.5), (-0.75, 1.2), (0.7, 1.2), (0.55, 0.55), (-0.25, 0.75))):
                person(c, m + a, y + b, 0.55, ("#1D4ED8", "#B45309", "#0F6868", "#7C3AED")[i % 4])
        if k == 4:
            for i in range(5):
                person(c, m - 1.5 + 0.55 * i, y + 0.45, 0.9, ("#1D4ED8", "#B45309", "#0F6868", "#7C3AED", "#BE123C")[i])
            rect(c, m + 1.1, y + 0.45, m + 1.85, y + 1.2, colour=GREY, width=1.5, fill=tint(GREY, 0.5))
            c.arrow((m - 1.2, y + 2.1), (m + 0.6, y + 2.1), width=1.2)
        if k == 5:
            c.rounded_rect(m - 1.0, y + 0.35, m + 1.0, y + 2.6, 0.12, color=GREY, width=1.6, fill="#ffffff")
            c.circle((m, y + 1.3), 0.72, color=GREY, width=2.4, fill=tint(WATER, 0.55))
            for a, b, q in ((-0.3, 1.1, "#B91C1C"), (0.15, 1.4, "#1D4ED8"), (0.25, 0.95, "#B45309")):
                c.circle((m + a, y + b), 0.2, color=q, fill=tint(q, 0.45))
            c.circle((m + 0.7, y + 2.35), 0.09, color=GREY, fill=GREY)
