"""E1, Chapter 2, fig:hai-lab-curl-frames. The home lab in four frames: wind, dry, read, and the box with damp air."""

from _e1 import WATER, page
from _e1_01 import bubble_text
from _e1_02 import STRUT, coil, tint

from chb.figlib import FILL, FULL, figure

YARN, EDGE, WOOD = "#D9B679", "#8A6A35", "#E8B84B"


def pencil(c, x, y, w, name, wound=True, dots=False):
    c.rounded_rect(x, y - 0.11, x + w, y + 0.11, 0.1, color="ink", width=0.8, fill=WOOD)
    if wound:
        for k in range(9):
            u = x + 0.42 + 0.135 * k
            c.path([(u, y - 0.17), (u + 0.09, y + 0.17)], color=EDGE, width=3.4)
            c.path([(u, y - 0.17), (u + 0.09, y + 0.17)], color=YARN, width=2.4)
        for u in (x + 0.22, x + 0.42 + 0.135 * 9):
            c.rounded_rect(u, y - 0.16, u + 0.16, y + 0.16, 0.02, color="#64748B", width=0.5, fill="#E2E8F0")
    if dots:
        for u, v in ((0.6, 0.32), (1.05, 0.38), (1.45, 0.31)):
            c.circle((x + u, y + v), 0.045, color=None, fill=WATER)
    c.text((x + w + 0.12, y), name, pos="right", gap=0)


def thread(c, a, b, turns, wide):
    pts = coil(a, b, turns, wide)
    c.path(pts, color=EDGE, width=2.8)
    c.path(pts, color=YARN, width=1.8)


@figure("e1-02-lab-curl-frames", size=(FULL, 3.4), kind="drawing",
        alt="Four frames. One: three pencils lie flat with yarn round them, A dry, B and C damp. Two: they lie on a high shelf for the night. Three: the threads lie on squared "
            "paper, A nearly straight, B and C as curls. Four: C lies in a box with a damp towel at the other side, and B lies outside.")
def frames(c):
    page(c, FULL, 3.4)
    W, H = 6.4, 3.9
    names = ("evening: wind", "the night: dry, high up", "morning: read the length", "one hour: C in damp air")
    for k, name in enumerate(names):
        x, y = 0.15 + (W + 0.35) * (k % 2), 4.4 - 4.2 * (k // 2)
        c.rounded_rect(x, y, x + W, y + H, 0.12, color="#64748B", width=0.8, fill="white", layer=FILL)
        bubble_text(c, (x + 0.42, y + H - 0.42), str(k + 1))
        c.text((x + 0.85, y + H - 0.42), STRUT + name, pos="right", gap=0)
        if k == 0:
            for j, (n, wet) in enumerate((("A", False), ("B", True), ("C", True))):
                pencil(c, x + 0.6, y + 2.75 - 0.95 * j, 2.6, n, dots=wet)
                c.text((x + 3.85, y + 2.75 - 0.95 * j), STRUT + ("wound damp" if wet else "wound dry"), pos="right", gap=0, color="mutedtext")
        elif k == 1:
            c.rounded_rect(x + 0.5, y + 1.75, x + 5.0, y + 1.95, 0.03, color="ink", width=0.8, fill="#D6BFA0")
            for u in (0.9, 4.4):
                c.path([(x + u, y + 1.75), (x + u, y + 1.25), (x + u + 0.25, y + 1.75)], color="ink", width=0.8)
            for j, n in enumerate("ABC"):
                u = x + 1.05 + 1.35 * j
                c.circle((u, y + 2.12), 0.17, color=EDGE, width=0.8, fill=YARN)
                c.circle((u, y + 2.12), 0.08, color="ink", width=0.6, fill=WOOD)
                c.text((u, y + 2.62), n)
            c.text((x + 2.75, y + 0.85), STRUT + "no small child, no animal", color="mutedtext")
        elif k == 2:
            for u in range(12):
                c.segment((x + 0.8 + 0.45 * u, y + 0.35), (x + 0.8 + 0.45 * u, y + 3.05), color="#A9C3DE", width=0.5)
            for v in range(7):
                c.segment((x + 0.8, y + 0.35 + 0.45 * v), (x + 5.75, y + 0.35 + 0.45 * v), color="#A9C3DE", width=0.5)
            c.path([(x + 0.8 + 4.6 * t / 20, y + 2.6 + (0.07 if t % 2 else -0.03)) for t in range(21)], color=EDGE, width=2.8)
            c.path([(x + 0.8 + 4.6 * t / 20, y + 2.6 + (0.07 if t % 2 else -0.03)) for t in range(21)], color=YARN, width=1.8)
            for v in (1.65, 0.75):
                thread(c, (x + 0.85, y + v), (x + 2.75, y + v), 7, 0.2)
            for v, n in ((2.6, "A"), (1.65, "B"), (0.75, "C")):
                c.text((x + 0.5, y + v), n)
        else:
            c.rounded_rect(x + 0.45, y + 0.5, x + 4.05, y + 2.5, 0.12, color="ink", width=1.0, fill=tint(WATER, 0.85), layer=FILL)
            c.rounded_rect(x + 0.3, y + 2.5, x + 4.2, y + 2.72, 0.06, color="ink", width=0.9, fill="#E2E8F0")
            c.rounded_rect(x + 0.62, y + 0.58, x + 1.5, y + 1.1, 0.15, color=WATER, width=0.9, fill=tint(WATER, 0.55))
            c.text((x + 1.06, y + 1.4), STRUT + "towel", color="#075985")
            thread(c, (x + 2.25, y + 0.95), (x + 3.5, y + 0.95), 5, 0.17)
            c.text((x + 2.9, y + 1.5), "C")
            thread(c, (x + 4.65, y + 0.95), (x + 5.85, y + 0.95), 6, 0.2)
            c.text((x + 5.25, y + 1.5), "B")
            c.segment((x + 0.2, y + 0.45), (x + 6.2, y + 0.45), color="ink", width=0.9)
