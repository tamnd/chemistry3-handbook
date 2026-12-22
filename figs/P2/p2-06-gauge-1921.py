"""P2, Chapter 6, fig:fas-gauge-1921. The gauge of 1921: air presses against the gas, and a contact shows the balance."""

import math

from _p2_06 import N2O5

from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

WATER, HG = "#2F6DB5", "#5B6470"


def tube(c, pts, w, fill="white", ends=(True, True)):
    """A glass tube of the width w along a path of horizontal and vertical parts: the glass, then the inside."""
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        before = pts[max(i - 1, 0)], pts[max(i, 1)]
        after = pts[min(i, len(pts) - 2)], pts[min(i + 1, len(pts) - 1)]
        turn = []
        for (ax, ay), (bx, by) in (before, after):
            n = math.hypot(bx - ax, by - ay)
            turn.append((-(by - ay) / n, (bx - ax) / n))
        nx, ny = (turn[0] if turn[0] == turn[1] else (turn[0][0] + turn[1][0], turn[0][1] + turn[1][1]))
        left.append((x + nx * w / 2, y + ny * w / 2))
        right.append((x - nx * w / 2, y - ny * w / 2))
    c.path(left + right[::-1], closed=True, color=None, fill=fill, layer=FILL)
    c.path(left, width=0.7)
    c.path(right, width=0.7)
    return left, right


@figure("p2-06-gauge-1921", size=(FULL, 3.0), kind="apparatus",
        alt="A drawing of the apparatus of 1921. A closed glass tube with the gas stands in a tank of water. At its "
            "top a thin glass wall with platinum faces a knob in a space with air. Wires join the wall and the knob "
            "to a cell and a galvanometer. A tube leads from the air to a mercury manometer with a levelling bulb.")
def gauge(c):
    gas = tint(N2O5, 0.45)
    # the tank of water
    c.path([(25, 0.5), (43, 0.5), (43, 19), (25, 19)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.path([(25, 20.5), (25, 0.5), (43, 0.5), (43, 20.5)], width=1.0)
    c.segment((25, 19), (43, 19), color=WATER, width=0.7)
    # the space with air, with the tube to the manometer
    tube(c, [(33, 14.6), (28.5, 14.6), (28.5, 23.5), (15, 23.5), (15, 4.0)], 1.0)
    c.path([(33.4, 13.0), (32, 14.0), (32, 20.0), (33.6, 21.6), (35.4, 21.6), (37, 20.0), (37, 14.0), (35.6, 13.0)],
           width=0.8, fill="white")
    c.path([(32, 14.15), (32, 15.05)], width=1.4, color="white")
    # the tube with the gas, and the thin wall at its top
    top = [(34.5 + 1.1 * math.cos(math.radians(t)), 16.6 + 0.8 * math.sin(math.radians(t))) for t in range(0, 181, 12)]
    foot = [(34.5 - 1.8 * math.cos(math.radians(t)), 3.2 - 1.6 * math.sin(math.radians(t))) for t in range(0, 181, 12)]
    c.path([*top, (33.4, 11.6), (32.7, 10.6), *foot, (36.3, 10.6), (35.6, 11.6)], closed=True, width=0.8, fill=gas)
    c.path(top, width=2.2, layer=MARK)
    # the knob
    c.path([(34.5, 18.6), (34.5, 22.6)], width=1.2)
    c.circle((34.5, 18.35), 0.5, color="ink", width=0.5, fill="ink")
    # the circuit
    c.path([(34.5, 22.6), (34.5, 27), (32.4, 27)], width=0.6)
    c.circle((31.4, 27), 1.0, color="ink", width=0.7, fill="white")
    c.arrow((31.0, 26.5), (31.8, 27.5), color="ink")
    c.path([(30.4, 27), (28.7, 27)], width=0.6)
    c.segment((28.7, 26.0), (28.7, 28.0), width=0.7)
    c.segment((28.1, 26.4), (28.1, 27.6), width=1.6)
    c.path([(28.1, 27), (26.6, 27), (26.6, 16.4), (32.6, 16.4), (33.4, 16.4)], width=0.6)
    # the manometer: the air presses the mercury down in the right arm
    tube(c, [(11, 21), (11, 3.5), (15, 3.5), (15, 23.5)], 1.0)
    for x, y in ((11, 16), (15, 8.5)):
        c.path([(x - 0.5, 4), (x + 0.5, 4), (x + 0.5, y), (x - 0.5, y)], closed=True, color=None, fill=HG)
    c.path([(10.5, 4), (10.5, 3), (15.5, 3), (15.5, 4)], closed=True, color=None, fill=HG)
    tube(c, [(4, 13), (4, 1.2), (13, 1.2), (13, 3)], 0.9, fill=HG)
    c.path([(3.55, 12.4), (1.8, 14.6), (1.8, 16), (6.2, 16), (6.2, 14.6), (4.45, 12.4)], closed=True, color=None, fill=HG)
    c.path([(3.55, 12.4), (1.8, 14.6), (1.8, 17.6)], width=0.7)
    c.path([(4.45, 12.4), (6.2, 14.6), (6.2, 17.6)], width=0.7)
    for y in (8.5, 16):
        c.segment((11.7, y), (14.3, y) if y > 10 else (14.3, y), color="muted", width=0.4)
    c.arrow((13, 12.2), (13, 16), color="ink")
    c.arrow((13, 12.2), (13, 8.5), color="ink")
    c.label((13, 12.2), "h", pos="right", gap=2)
    # names
    c.text((13, 0), "mercury manometer", pos="below", gap=4)
    c.text((4, 18.2), "levelling bulb", pos="above", gap=2)
    c.text((31.4, 28.3), "galvanometer", pos="above", gap=2)
    for y, p, words in ((21.4, (36.0, 20.0), "air"), (18.35, (35.1, 18.35), "knob"),
                        (15.6, (35.65, 16.9), "thin glass with platinum"), (8, (35.4, 8), "the gas"),
                        (3, (41.5, 3), "water at a constant temperature")):
        c.segment((44.2, y), p, color="muted", width=0.5)
        c.text((44.2, y), words, pos="right", gap=2)
