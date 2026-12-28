"""T4, Chapter 11, fig:btx-lab-paper-and-cotton. The three stations of the home lab. Not to one scale."""

from _t4_11 import FULL, GREY, MASS, arrow, figure, page, rect, tint, words

H = 2.5
BLUE = "#1E6FD0"


def bowl(c, x, y, ink):
    c.polygon([(x - 1.35, y + 0.75), (x + 1.35, y + 0.75), (x + 0.95, y - 0.35), (x - 0.95, y - 0.35)], fill=tint(BLUE, ink), color=None)
    c.path([(x - 1.5, y + 1.1), (x - 0.95, y - 0.35), (x + 0.95, y - 0.35), (x + 1.5, y + 1.1)], width=1.4)


@figure("t4-11-lab-paper-and-cotton", size=(FULL, H), kind="apparatus",
        alt="Three stations. One: a bowl with blue water and two squares in it, ten minutes. Two: a bowl with clear water in which one square is rinsed, five times, fresh water each time. Three: a phone on a stack of books over two squares and a colour card.")
def draw(c):
    page(c, FULL, H)
    for x, n, t in ((2.3, "1", ["both squares,", "10 minutes"]), (6.8, "2", ["one square at a time,", "fresh water each time"]), (11.3, "3", ["a picture", "beside the card"])):
        words(c, x, 1.0, t)
        c.circle((x - 1.8, 5.6), 0.28, color="ink", width=1.0, fill=tint(MASS, 0.75))
        c.text((x - 1.8, 5.6), n, pos="center", gap=0)
    bowl(c, 2.3, 2.9, 0.25)
    for s in (-0.45, 0.5):
        rect(c, 2.3 + s - 0.36, 2.75, 2.3 + s + 0.36, 3.4, "ink", 0.8, tint(BLUE, 0.45))
    words(c, 1.85, 5.0, "paper")
    words(c, 3.2, 5.0, "cotton")
    c.segment((1.85, 4.75), (1.85, 3.45), width=0.7)
    c.segment((2.95, 4.75), (2.8, 3.45), width=0.7)
    bowl(c, 6.8, 2.9, 0.85)
    rect(c, 6.45, 2.85, 7.15, 3.5, "ink", 0.8, tint(BLUE, 0.6))
    arrow(c, [(5.9, 4.4), (6.45, 4.9), (7.15, 4.9), (7.7, 4.4)], "round")
    words(c, 6.8, 5.35, "5 rinsings each")
    arrow(c, [(4.1, 3.2), (5.0, 3.2)], colour="ink")
    arrow(c, [(8.6, 3.2), (9.5, 3.2)], colour="ink")
    for k in range(6):
        rect(c, 10.05 + 0.42 * k, 1.75, 10.47 + 0.42 * k, 2.15, "ink", 0.6, tint(BLUE, 1 - 0.19 * k) if k else "#ffffff")
    for s, sh in ((-0.6, 0.55), (0.6, 0.65)):
        rect(c, 11.3 + s - 0.42, 2.35, 11.3 + s + 0.42, 3.1, "ink", 0.8, tint(BLUE, sh))
    c.rounded_rect(10.5, 4.3, 12.1, 4.65, 0.08, color="ink", width=1.1, fill=tint(GREY, 0.5))
    c.circle((11.3, 4.24), 0.09, color="ink", width=0.7, fill="ink")
    c.path([(11.2, 4.12), (10.3, 3.2)], width=0.7, dash="dotted")
    c.path([(11.4, 4.12), (12.3, 3.2)], width=0.7, dash="dotted")
    words(c, 11.3, 5.05, "phone")
