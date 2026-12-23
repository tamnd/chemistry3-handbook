"""S1, Chapter 11, fig:new-jobs. Five clean old things and their new jobs."""

import numpy as np
from _s1 import CM, INK, MATERIALS, Art, box, oval, page, spline, teddy, tube
from _s1_11 import CARD, CARD_LINE, arrow, carton, news

from chb.figlib import FULL, figure

COLOURS = "real"
SOCK, SOCK_LINE, BAND = "#F2B84B", "#7A5B10", "#4C93B5"


def bee(a):
    """The bee on the honey jar."""
    a.shape(oval((-0.16, 0.24), 0.17, 0.11, 40), "#FFFFFF", INK, 0.7)
    a.shape(oval((0.12, 0.24), 0.17, 0.11, 130), "#FFFFFF", INK, 0.7)
    a.shape(oval((0, 0), 0.32, 0.2), "#F2C230", INK, 1.0)
    for x in (-0.1, 0.08):
        a.stroke([(x, -0.18), (x, 0.18)], INK, 2.2, soft=False)


def jar(a, pencils=False):
    line = "#8A6A1E"
    body = spline([(-0.7, 0.1), (0, 0.02), (0.7, 0.1), (0.76, 0.8), (0.7, 1.4), (0.52, 1.62), (0.52, 1.75), (-0.52, 1.75), (-0.52, 1.62), (-0.7, 1.4), (-0.76, 0.8)])
    if pencils:
        for x, t, col in ((-0.24, 9, "#E4483C"), (0.02, -2, "#3E9B5B"), (0.26, -12, "#3D66A8")):
            b = a.sub((x, 0.3), 1.0, turn=t)
            b.shape(box(-0.1, 0, 0.1, 2.2, 0.02), col, INK, 1.0)
            b.shape(np.array([(-0.1, 2.2), (0.1, 2.2), (0, 2.5)]), "#EBC796", INK, 1.0)
            b.shape(np.array([(-0.04, 2.38), (0.04, 2.38), (0, 2.5)]), INK, INK, 0.6)
    a.shape(body, "#FDF3CF", None, opacity=0.72 if pencils else None)
    a.shape(body, "none", line, 1.4)
    a.shape(oval((0, 1.75), 0.52, 0.1), "none" if pencils else "#FFFBEA", line, 1.2)
    a.shape(oval((0, 0.8), 0.5, 0.42), "#FFFFFF", line, 1.0)
    bee(a.sub((0, 0.78)))


def sock(a, puppet=False):
    p = spline([(-0.42, 2.2), (-0.4, 1.2), (-0.42, 0.65), (0.1, 0.15), (0.85, 0.05), (1.12, 0.35), (0.95, 0.68), (0.4, 0.85), (0.36, 1.4), (0.42, 2.2)])
    if not puppet:
        a.shape(p, SOCK, SOCK_LINE, 1.4)
        a.shape(box(-0.45, 1.95, 0.45, 2.3, 0.06), BAND, SOCK_LINE, 1.2)
        a.stroke([(-0.38, 0.62), (-0.1, 0.78), (0.0, 0.3)], SOCK_LINE, 1.0)
        a.stroke([(0.72, 0.62), (0.68, 0.3), (0.82, 0.06)], SOCK_LINE, 1.0)
        return
    # on a hand: the heel is the head, the toe is the mouth
    a.shape(tube([(0, 0.0), (0, 0.45)], 0.62, 0.6, soft=False), "#F4CFA6", INK, 1.2)
    a.shape(spline([(-0.42, 0.3), (0.42, 0.3), (0.42, 1.15), (0.9, 1.22), (1.35, 1.42), (1.2, 1.62), (0.55, 1.6), (1.25, 1.75), (1.35, 1.98), (0.85, 2.3), (0.1, 2.42), (-0.4, 2.1), (-0.48, 1.3)]), SOCK, SOCK_LINE, 1.4)
    a.shape(np.array([(0.42, 1.52), (1.22, 1.46), (1.22, 1.72), (0.42, 1.62)]), "#B5453A", SOCK_LINE, 1.0)
    a.shape(box(-0.45, 0.25, 0.45, 0.55, 0.06), BAND, SOCK_LINE, 1.2)
    a.dot((0.38, 2.12), 0.17, "#FFFFFF", INK, 1.1)
    a.dot((0.43, 2.12), 0.08, INK)
    for t in (-0.36, -0.12, 0.12):
        a.stroke([(t, 2.3 + 0.2 * (t + 0.36)), (t - 0.14, 2.75)], "#8E241C", 2.6, soft=False)


def pot(a, plant=False):
    fill, line, _ = MATERIALS["plastic"]
    if plant:
        a.stroke([(0, 1.1), (0.03, 1.7), (0, 2.2)], "#2F6B38", 2.4)
        for x, y, t in ((0, 1.45, 25), (0, 1.55, 155), (0.02, 1.85, 35), (0.02, 1.9, 145), (0, 2.15, 90)):
            b = a.sub((x, y), 0.62, turn=t)
            b.shape(spline([(0, 0), (0.5, 0.26), (1.05, 0), (0.5, -0.26)]), "#5FAF62", "#2F6B38", 1.0)
    a.made(np.array([(-0.5, 0.02), (0.5, 0.02), (0.72, 1.15), (-0.72, 1.15)]), "plastic")
    a.shape(oval((0, 1.15), 0.72, 0.15), "#8A6240" if plant else "#FFD0C8", line, 1.2)


def hat(a):
    """A hat folded from a page of the newspaper."""
    p = np.array([(-1.3, 0.0), (1.3, 0.0), (1.1, 0.5), (0.72, 0.5), (0, 1.55), (-0.72, 0.5), (-1.1, 0.5)])
    a.shape(p, "#F3F0E6", "#5B6472", 1.4)
    for y in (0.7, 0.86, 1.02, 1.18):
        w = 0.6 * (1.45 - y) / 0.9
        a.stroke([(-w, y), (w, y)], "#5B6472", 0.9, soft=False)
    a.stroke([(-1.1, 0.5), (1.1, 0.5)], "#5B6472", 1.4, soft=False)
    a.stroke([(-1.0, 0.27), (1.0, 0.27)], "#5B6472", 3.0, soft=False)


def house(c, at, s):
    """The box of card stands on its side with a door and a window, and Teddy looks out."""
    a = Art(c, at, s)
    a.shape(np.array([(-1.75, 1.9), (0, 3.0), (1.75, 1.9)]), "#E7CB98", CARD_LINE, 1.4)
    a.shape(box(-1.5, 0, 1.5, 1.95, 0.03), CARD, CARD_LINE, 1.4)
    a.shape(box(-1.15, 0.0, 0.25, 1.6, 0.05), "#6E5230", CARD_LINE, 1.2)
    a.shape(box(0.55, 0.75, 1.2, 1.4, 0.03), "#6E5230", CARD_LINE, 1.2)
    a.stroke([(0.87, 0.75), (0.87, 1.4)], CARD_LINE, 2.0, soft=False)
    teddy(c, a.T((-0.45, 0.02))[0], 0.3 * s, left=(-1.3, 1.0), right=(1.3, 1.0))


@figure("s1-11-new-jobs", size=(FULL, 3.4), kind="drawing",
        alt="Five cards, and on each one an arrow from an old thing to its new job. A jar with a bee on it holds three pencils. A box of card is a house, and "
            "Teddy sits in its door. A sock on a hand is a puppet. A plastic pot has a green plant in it. A page of a newspaper is a hat.")
def new_jobs(c):
    page(c, FULL, 3.4)
    a, h = Art(c), CM * 3.4 / 2
    places = []
    for n, y in ((2, h + 0.1), (3, 0.05)):
        w = (13.36 - 0.25 * (n - 1)) / n
        for k in range(n):
            x = 0.05 + k * (w + 0.25)
            a.shape(box(x, y, x + w, y + h - 0.15, 0.25), "#FFFFFF", "#C9B99C", 1.2)
            places.append((x, y, w))
    (x1, y1, w1), (x2, y2, _), (x3, y3, w3), (x4, y4, _), (x5, y5, _) = places
    jar(Art(c, (x1 + 1.45, y1 + 0.6), 1.35))
    jar(Art(c, (x1 + 5.0, y1 + 0.45), 1.2), pencils=True)
    arrow(a, [(x1 + w1 / 2 - 0.5, y1 + 1.8), (x1 + w1 / 2 + 0.45, y1 + 1.8)])
    carton(Art(c, (x2 + 1.4, y2 + 0.8), 0.78))
    house(c, (x2 + 4.8, y2 + 0.55), 0.88)
    arrow(a, [(x2 + 2.6, y2 + 1.4), (x2 + 3.38, y2 + 1.4)])
    mid = x3 + w3 / 2
    sock(Art(c, (x3 + 0.68, y3 + 0.85), 0.9))
    sock(Art(c, (x3 + 2.85, y3 + 0.6), 0.92), puppet=True)
    arrow(a, [(mid - 0.75, y3 + 2.2), (mid + 0.1, y3 + 2.2)])
    pot(Art(c, (x4 + 0.95, y4 + 0.8), 1.0))
    pot(Art(c, (x4 + 3.35, y4 + 0.6), 0.98), plant=True)
    arrow(a, [(x4 + 1.78, y4 + 1.5), (x4 + 2.52, y4 + 1.5)])
    news(Art(c, (x5 + 0.92, y5 + 0.85), 0.85))
    hat(Art(c, (x5 + 3.2, y5 + 1.05), 0.74))
    arrow(a, [(x5 + 1.8, y5 + 1.9), (x5 + 2.62, y5 + 1.9)])
