"""B1, Chapter 9, fig:inh-lab-tray. The tray of the lab from above, with 10 plain discs and 20 with a cross."""

from _b1 import page
from _b1_08 import say, scatter
from chb.figlib import FULL, figure

COLOURS = "real"
SCALE = 0.19                                              # cm on the page for 1 cm
R = 1.25 * SCALE


def disc(c, p, crossed):
    c.circle(p, R, n=40, fill="#F5EFDF", color="#A99B78", width=0.8)
    if crossed:
        d = 0.5 * R
        for k in (-1, 1):
            c.segment((p[0] - d, p[1] - k * d), (p[0] + d, p[1] + k * d), color="#1F2937", width=1.2)


@figure("b1-09-lab-wrong-discs", size=(FULL, 2.75), kind="apparatus",
        alt="A brown tray from above with thirty pale discs of card, 20 of them with a cross. At the right one plain disc with the words sugar, 10 discs, and one disc with a cross with the words wrong disc, 20 discs.")
def draw(c):
    page(c, FULL, 2.75)
    x, y, w, h = 0.5, 1.0, 40 * SCALE, 30 * SCALE * 0.95
    c.rounded_rect(x - 0.15, y - 0.15, x + w + 0.15, y + h + 0.15, 0.2, fill="#8B5E34", color="#5B3A1C", width=1.0)
    c.rounded_rect(x, y, x + w, y + h, 0.12, fill="#C89B6A", color="#7A5530", width=0.7)
    places = scatter(30, x + 0.4, y + 0.4, x + w - 0.4, y + h - 0.4, 0.8, 9)
    for k, p in enumerate(places):
        disc(c, p, k >= 10)
    for k, words in enumerate((("plain disc: sugar", "10 on the tray"), ("wrong disc", "20 on the tray"))):
        q = (9.2, 4.9 - 2.0 * k)
        disc(c, q, k == 1)
        say(c, (q[0] + 0.45, q[1] + 0.22), words[0], "right", gap=0)
        say(c, (q[0] + 0.45, q[1] - 0.25), words[1], "right", "mutedtext", gap=0)
    say(c, (x + w / 2, 0.45), "tray, 40 cm wide", "center", "mutedtext")
