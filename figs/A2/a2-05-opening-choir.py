"""A2, Chapter 5, fig:ifr-opening. The bonds as singers on the line of the wavenumbers. The notes are the computed ones of tbl:ifr-seven-bonds."""

import math

from _a2_05 import FULL, INFRARED, SMALL, WIDTH, ball, page, pencil, reduced

from chb.figlib import figure

H = 2.9
SINGERS = (("O", "H", 770, 1), ("C", "H", 500, 1), ("C", "C", 1590, 3), ("C", "O", 1200, 2), ("C", "O", 500, 1), ("C", "C", 350, 1))
NOTE = {(a, b, n): pencil(k, round(reduced(a, b), 3)) for a, b, k, n in SINGERS}
assert [round(v) for v in NOTE.values()] == [3713, 3021, 2121, 1724, 1113, 995]


@figure("a2-05-opening-choir", size=(FULL, H), kind="drawing",
        alt="Six singers on a line that goes from 4000 at the left to 600 at the right. Each is a bond with a face: O-H at 3713, C-H at 3021, a triple bond at 2121, C=O by itself in the middle at 1724, and C-O at 1113 close to C-C at 995.")
def choir(c):
    page(c, FULL, H)
    x = lambda v: 0.5 + (4000 - v) / 3400 * (WIDTH - 1.0)
    floor = 1.45
    c.arrow((x(600) + 0.3, floor), (0.1, floor), width=1.0)
    c.text((x(3990) + 0.1, 0.42), "\\strut high notes", size=SMALL)
    c.text((x(700), 0.42), "\\strut low notes", size=SMALL)
    for a, b, k, n in SINGERS:
        v = NOTE[a, b, n]
        lit = (a, b, n) == ("C", "O", 2)
        px, colour = x(v), INFRARED if lit else "ink"
        dx = {1113: -0.28, 995: 0.28}.get(round(v), 0)                      # the two at the right would stand on one another
        top = 4.25 if lit else 3.6
        bx = px + dx
        c.segment((px, floor - 0.12), (px, floor + 0.12), color=colour, width=1.6)
        c.text((bx + (0.12 if dx > 0 else -0.12 if dx < 0 else 0), floor - 0.45), f"\\strut {v:.0f}", color=colour, size=SMALL)
        c.path([(px, floor + 0.12), (bx, floor + 0.45)], color=colour, width=1.2)
        # the body: the upper atom sings, the lower one stands on the line
        rl, ru = 0.42, 0.25 if b == "H" else 0.42
        y0, y1 = floor + 0.45 + rl, top
        for s in {1: (0,), 2: (-0.07, 0.07), 3: (-0.12, 0, 0.12)}[n]:
            c.segment((bx + s, y0 + 0.9 * rl), (bx + s, y1 - 0.9 * ru), color=colour, width=1.4)
        ball(c, bx, y0, a, rl)
        ball(c, bx, y1, b, ru, words=False)
        white = "ink" if b == "H" else "white"
        e = 0.36 * ru
        for s in (-1, 1):
            c.circle((bx + s * e, y1 + 0.25 * ru), 0.1 * ru, n=20, color=None, fill=white)
        c.circle((bx, y1 - 0.36 * ru), 0.24 * ru, n=30, color=white, width=0.9)
        # the sound: three arcs above the mouth
        for j in range(3 if lit else 2):
            r = ru + 0.18 + 0.17 * j
            c.path([(bx + r * math.cos(math.radians(t)), y1 + r * math.sin(math.radians(t))) for t in range(50, 131, 8)], color=colour, width=1.0)
        name = {1: "-", 2: "=", 3: "$\\equiv$"}[n]
        c.text((bx, top + ru + 0.75 + (0.17 if lit else 0)), f"\\strut {a}{name}{b}", color=colour, size="small")
