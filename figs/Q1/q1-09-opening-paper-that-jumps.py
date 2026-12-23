"""Q1, Chapter 9, fig:nud-opening. A rubbed balloon over bits of paper on a table, and one atom of the paper drawn large."""

from _q1_09 import FULL, INK, W, lean, math, page, random, text

from chb.figlib import figure

H = 3.1
COLOURS = "real"                                                   # a red balloon, white paper, a wooden table
RED, WOOD, PAPER = "#D9463B", "#C79A63", "#FDFCF7"


@figure("q1-09-opening-paper-that-jumps", size=(FULL, H), kind="drawing",
        alt="A red balloon with small minus signs hangs over a wooden table. Under it some bits of paper stand on their edges and some are in the air, and two stick to the balloon. Bits far away lie flat. "
            "At the right one atom of the paper drawn large: its cloud has moved a little, away from the balloon.")
def paper(c):
    page(c, FULL, H)
    c.path([(0.2, 0.35), (9.0, 0.35), (8.55, 1.75), (0.75, 1.75)], closed=True, color="#8A6236", width=0.8, fill=WOOD)
    c.path([(0.2, 0.35), (9.0, 0.35), (9.0, 0.12), (0.2, 0.12)], closed=True, color="#8A6236", width=0.8, fill="#A97C48")
    bx, by, rx, ry = 4.6, 5.3, 1.65, 1.95
    pts = [(bx + rx * math.cos(t) * (1 + 0.06 * math.sin(t)), by - ry * math.sin(t)) for t in [2 * math.pi * k / 90 for k in range(90)]]
    c.path(pts, closed=True, color="#9E2B22", width=1.0, fill=RED)
    c.path([(bx - 0.75 + 0.35 * math.cos(t), by + 0.95 + 0.5 * math.sin(t)) for t in [2 * math.pi * k / 40 for k in range(40)]], closed=True, color=None, fill="#F0948B")
    c.path([(bx - 0.12, by + ry + 0.16), (bx + 0.12, by + ry + 0.16), (bx, by + ry - 0.05)], closed=True, color="#9E2B22", width=0.6, fill=RED)
    for a in range(-150, -20, 20):
        t = math.radians(a)
        text(c, bx + (rx - 0.3) * math.cos(t), by + (ry - 0.32) * math.sin(t), "$-$", "#FFFFFF", size="small")

    def bit(x, y, s, turn, flat=1.0):
        t = math.radians(turn)
        q = [(-s, -s * flat), (s, -s * flat * 0.8), (s * 0.85, s * flat), (-s * 0.9, s * flat * 0.9)]
        c.path([(x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)) for u, v in q], closed=True, color="#6B7280", width=0.7, fill=PAPER)

    r = random.Random(4)
    for x, y in ((1.2, 1.2), (1.9, 0.75), (2.35, 1.4), (7.1, 0.8), (7.6, 1.35), (6.5, 1.45), (8.2, 0.7), (3.0, 0.8)):
        bit(x, y, 0.2, r.uniform(-20, 20), 0.35)
    for x, y, a in ((3.9, 1.35, 80), (4.55, 1.1, 95), (5.3, 1.4, 70)):
        bit(x, y, 0.2, a, 0.35)
    for x, y, a in ((4.2, 2.2, 40), (5.0, 2.55, -30), (5.45, 2.05, 65)):
        bit(x, y, 0.2, a, 0.6)
    for x, y, a in ((3.75, 3.52, -28), (4.9, 3.3, 12)):
        bit(x, y, 0.21, a, 0.45)
    lean(c, 11.3, 3.6, 1.45, 0.28, -90)
    text(c, 11.3, 6.3, "one atom of the paper", INK)
    text(c, 11.3, 5.75, "has two ends now", INK)
    c.segment((5.65, 2.05), (9.75, 3.2), color=INK, width=0.5, dash="dotted")
    c.circle((5.45, 2.05), 0.07, n=20, color=INK, width=0.5)
