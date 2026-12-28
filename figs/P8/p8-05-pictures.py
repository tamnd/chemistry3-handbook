"""P8, Chapter 5: the drawings. A lamp that cleans itself, molecules on seats seen from the side and from above, and the ideas in one picture each."""

import random
from itertools import combinations

from _p8_gas import theta
from _p8_seats import (
    BACK,
    FILL,
    FULL,
    GREY,
    INK,
    OTHER,
    PRICE,
    PULL,
    SEAT,
    SOLID,
    Plot,
    ball,
    board,
    card,
    figure,
    lines,
    math,
    np,
    page,
    solid,
    tint,
    way,
    words,
)

HOT = "#C2410C"


def lamp(c, x, y, r, free, stuck, glow, seed):
    """A glass bulb with a wire. free: molecules in the gas; stuck: atoms on the glass."""
    turn = [math.radians(a) for a in np.linspace(-62, 242, 90)]
    wall = [(x + r * math.cos(t), y + r * math.sin(t)) for t in turn]
    neck = [(x - 0.47 * r, y - 1.35 * r), *wall[::-1], (x + 0.47 * r, y - 1.35 * r)]
    c.polygon(neck, fill="#F8FAFC", color=None, layer=BACK)
    c.path(neck, color=INK, width=1.8)
    c.polygon([(x - 0.47 * r, y - 1.35 * r), (x + 0.47 * r, y - 1.35 * r), (x + 0.4 * r, y - 1.75 * r), (x - 0.4 * r, y - 1.75 * r)], fill="#9CA3AF", color=INK, width=1.0)
    for s in (-1, 1):
        c.segment((x + s * 0.2 * r, y - 1.35 * r), (x + s * 0.42 * r, y + 0.1 * r), color=GREY, width=1.2)
    k = np.linspace(-1, 1, 41)
    c.path([(x + 0.42 * r * u, y + 0.1 * r + 0.1 * r * math.cos(9 * math.pi * u / 2) * (1 if abs(u) < 1 else 0)) for u in k], color=HOT if glow else GREY, width=2.2)
    rng = random.Random(seed)
    put, gap = [], 0.3 * r
    while len(put) < free:
        gap *= 0.998                            # the space is small, so the molecules may come nearer after each try
        a, b = rng.uniform(-0.8, 0.8) * r, rng.uniform(-0.75, 0.8) * r
        if math.hypot(a, b) > 0.8 * r or (abs(a) < 0.55 * r and -r < b < 0.32 * r) or any(math.hypot(a - u, b - v) < gap for u, v in put):
            continue
        put.append((a, b))
        t = rng.uniform(0, math.pi)
        for s in (-1, 1):
            c.circle((x + a + s * 0.055 * r * math.cos(t), y + b + s * 0.055 * r * math.sin(t)), 0.06 * r, color=SEAT, fill=tint(SEAT, 0.85), width=0.9)
    for k in range(stuck):
        t = math.radians(-55 + 290 * (k + 0.5) / stuck)
        c.circle((x + 0.935 * r * math.cos(t), y + 0.935 * r * math.sin(t)), 0.055 * r, color=INK, fill=tint(SEAT, 0.3), width=0.9)


@figure("p8-05-opening-bulb", size=(FULL, 3.5), aspect="auto", kind="story",
        alt="Three glass bulbs with a glowing wire. In the first one many molecules fly about. In the second one a few are left and small balls sit on the inside of the glass. "
            "In the third one no molecule is left in the space and the glass is covered with one row of balls. The needle of a gauge goes down from bulb to bulb.")
def bulb(c):
    """P8, Chapter 5, fig:sts-opening."""
    page(c, FULL, 3.5)
    for k, (free, stuck, a) in enumerate(((13, 0, 35), (5, 14, 95), (0, 34, 150))):
        x = 2.25 + 4.45 * k
        lamp(c, x, 5.6, 1.85, free, stuck, True, 7 + k)
        words(c, x, 8.35, ("\\textbf{at the start}", "\\textbf{some minutes later}", "\\textbf{after 20 minutes}")[k])
        g = (x + 0.0, 1.2)
        c.path([(g[0] + 0.75 * math.cos(t), g[1] + 0.75 * math.sin(t)) for t in np.linspace(0, math.pi, 40)], color=INK, width=1.1)
        c.segment((g[0] - 0.75, g[1]), (g[0] + 0.75, g[1]), color=INK, width=1.1)
        t = math.radians(a)
        way(c, g, (g[0] + 0.62 * math.cos(t), g[1] + 0.62 * math.sin(t)), color=HOT, width=1.4)
        words(c, g[0] - 0.95, g[1] + 0.15, "0", size="footnotesize")
        words(c, x, 0.55, ("gas in the space", "less gas", "hardly any gas left")[k])


@figure("p8-05-three-views-seats", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Left: a heap of black grains in a glass tube. Middle: a row of seats on a solid, five of nine with a molecule, and molecules in the gas above. Right: the curve of the "
            "law, the share of the seats against the pressure.")
def views(c):
    """P8, Chapter 5, fig:sts-three-views."""
    page(c, FULL, 2.5)
    rng = random.Random(3)
    c.polygon([(0.6, 5.4), (0.6, 1.3), (0.9, 1.0), (3.1, 1.0), (3.4, 1.3), (3.4, 5.4)], fill="#F8FAFC", color=None, layer=BACK)
    c.path([(0.6, 5.4), (0.6, 1.3), (0.9, 1.0), (3.1, 1.0), (3.4, 1.3), (3.4, 5.4)], color=INK, width=1.5)
    for row in range(5):
        for k in range(8 - row % 2):
            x, y = 0.9 + 0.31 * k + 0.155 * (row % 2), 1.25 + 0.28 * row
            m = 6
            c.polygon([(x + rng.uniform(0.13, 0.19) * math.cos(2 * math.pi * q / m + 0.3), y + rng.uniform(0.13, 0.19) * math.sin(2 * math.pi * q / m + 0.3)) for q in range(m)],
                      fill="#4B5563", color=INK, width=0.6)
    words(c, 2.0, 0.4, "grains of carbon in a gas")
    s = solid(c, 4.6, 8.8, 2.3, 9, 0.2, depth=1.2)
    for k in (0, 1, 3, 4, 7):
        ball(c, *s[k], 0.2)
    for x, y in ((5.0, 4.6), (6.3, 3.9), (7.6, 4.9), (8.5, 3.7)):
        ball(c, x, y, 0.2, sits=False)
    words(c, 6.7, 0.4, "molecules on seats")
    f = Plot(c, (9.9, 1.4, 13.2, 5.0), (0, 6), (0, 1))
    f.axes(xticks=(), yticks=(0, 0.5, 1))
    f.curve(theta, color=SEAT, width=1.9)
    words(c, 11.5, 4.1, "$\\theta = \\dfrac{Kp}{1+Kp}$")
    words(c, 11.5, 1.05, "pressure")
    words(c, 11.5, 0.4, "the law")


@figure("p8-05-look-here-first", size=(FULL, 1.9), aspect="auto", kind="particles",
        alt="A solid with twelve seats. Six molecules sit. One molecule flies down to an empty seat, and another one leaves its seat. Both arrows are drawn with the same strength.")
def first(c):
    """P8, Chapter 5, fig:sts-look."""
    page(c, FULL, 1.9)
    s = solid(c, 0.4, 10.2, 1.4, 12, 0.3, depth=0.9)
    for k in (0, 1, 4, 5, 7, 10):
        ball(c, *s[k], 0.3)
    ball(c, s[2][0] + 0.9, 3.9, 0.3, sits=False)
    way(c, (s[2][0] + 0.75, 3.5), (s[2][0] + 0.08, 1.9), color=SEAT, width=2.0)
    ball(c, s[8][0] + 0.9, 3.9, 0.3, sits=False)
    way(c, (s[8][0] + 0.08, 1.9), (s[8][0] + 0.75, 3.5), color=GREY, width=2.0)
    words(c, s[2][0] + 1.4, 3.9, "one lands", pos="right", color=SEAT)
    words(c, s[8][0] + 1.4, 3.9, "one leaves", pos="right", color=GREY)
    lines(c, 10.6, 1.9, ["\\textbf{Look here first.}", "Both go on", "all the time."])


@figure("p8-05-words-ad-and-ab", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two blocks. On the left block balls sit only on the outer edge: adsorption, on the surface. In the right block balls are spread through the inside: absorption, "
            "into the inside.")
def ad_ab(c):
    """P8, Chapter 5, fig:sts-ad-and-ab."""
    page(c, FULL, 2.3)
    s = solid(c, 0.6, 5.8, 3.4, 9, 0.24, depth=2.1)
    for p in s:
        ball(c, *p, 0.24)
    words(c, 3.2, 2.2, "nothing inside", color=GREY)
    words(c, 3.2, 4.9, "\\textbf{ad}sorption: \\emph{on} the surface")
    words(c, 3.2, 0.7, "carbon and butane")
    c.polygon([(7.6, 1.3), (12.8, 1.3), (12.8, 3.4), (7.6, 3.4)], fill=tint(PULL, 0.8), color=INK, width=1.0)
    rng = random.Random(5)
    for i in range(5):
        for j in range(2):
            ball(c, 8.2 + i + rng.uniform(-0.15, 0.15), 1.85 + 1.0 * j + rng.uniform(-0.15, 0.15), 0.24)
    words(c, 10.2, 4.9, "\\textbf{ab}sorption: \\emph{into} the inside")
    words(c, 10.2, 0.7, "water and carbon dioxide")


@figure("p8-05-hits-on-one-seat", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Four rows, one for each pressure of nitrogen at 25 degrees Celsius. At 1 bar a seat is hit every 3.5 nanoseconds. At 1 pascal every 0.35 milliseconds. At a "
            "thousandth of a pascal every 0.35 seconds. At one ten-millionth of a pascal once in an hour. The picture of the gas gets emptier from row to row.")
def hits(c):
    """P8, Chapter 5, fig:sts-hits."""
    page(c, FULL, 2.7)
    words(c, 0.3, 6.45, "pressure of nitrogen", pos="right", color=GREY)
    words(c, 6.4, 6.45, "the gas above the seat", color=GREY)
    words(c, 9.0, 6.45, "one hit on one seat in", pos="right", color=GREY)
    rows = (("1 bar, the air", "3.5 nanoseconds", 24), ("1 Pa", "0.35 milliseconds", 9), ("$10^{-3}$ Pa", "0.35 seconds", 4), ("$10^{-7}$ Pa, a good vacuum", "about an hour", 1))
    rng = random.Random(11)
    for k, (p, t, m) in enumerate(rows):
        y = 4.75 - 1.45 * k
        words(c, 0.3, y + 0.55, p, pos="right")
        c.rounded_rect(4.9, y, 7.9, y + 1.15, 0.08, color=GREY, fill="white", width=0.7, layer=BACK)
        put = []
        for _ in range(4000):
            a, b = rng.uniform(5.1, 7.7), rng.uniform(y + 0.42, y + 1.0)
            if len(put) < m and all(math.hypot(a - u, b - v) > 0.25 for u, v in put):
                put.append((a, b))
                ball(c, a, b, 0.09, sits=False)
        c.polygon([(4.9, y), (7.9, y), (7.9, y + 0.18), (4.9, y + 0.18)], fill=SOLID, color=None, layer=FILL)
        c.segment((6.3, y + 0.18), (6.5, y + 0.18), color=HOT, width=2.4)
        words(c, 9.0, y + 0.55, t, pos="right")


@figure("p8-05-check-warm-the-tube", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two closed tubes with carbon and gas and a gauge on each. The left tube is at 25 degrees Celsius. The right tube is the same one at 75 degrees, and its gauge has a "
            "question mark.")
def warm(c):
    """P8, Chapter 5, fig:sts-check-warm."""
    page(c, FULL, 2.2)
    for k, x in enumerate((1.2, 7.6)):
        c.rounded_rect(x, 1.3, x + 4.2, 2.9, 0.3, color=INK, fill="#F8FAFC", width=1.5, layer=BACK)
        rng = random.Random(4)
        for j in range(9):
            for i in range(3):
                c.circle((x + 0.35 + 0.24 * j + 0.12 * (i % 2), 1.45 + 0.22 * i), 0.12, color=INK, fill="#4B5563", width=0.5)
        for _ in range(5):
            ball(c, x + rng.uniform(2.9, 4.0), rng.uniform(1.6, 2.7), 0.1, sits=False)
        c.segment((x + 3.4, 2.9), (x + 3.4, 3.4), color=INK, width=1.4)
        c.circle((x + 3.4, 4.0), 0.6, color=INK, fill="white", width=1.4)
        if k:
            words(c, x + 3.4, 4.0, "\\textbf{?}")
        else:
            way(c, (x + 3.4, 4.0), (x + 3.1, 4.4), color=HOT, width=1.4)
        words(c, x + 2.1, 0.75, ("25 °C, closed", "the same tube at 75 °C")[k])
    way(c, (5.8, 2.1), (7.2, 2.1), color=GREY, width=1.6)


ONE = {0, 3, 7, 8, 13, 16, 18, 22, 25, 27, 30, 34}
TWO = {1, 3, 6, 10, 13, 15, 20, 22, 26, 28, 33, 35}


@figure("p8-05-same-share-other-molecules", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Two boards of 36 seats, seen from above. Each has twelve molecules. Only three of the seats that were taken on the left are still taken on the right.")
def same(c):
    """P8, Chapter 5, fig:sts-same-share."""
    page(c, FULL, 2.3)
    board(c, 0.6, 1.0, 9, 4, ONE, 0.6, 0.22)
    board(c, 7.5, 1.0, 9, 4, TWO, 0.6, 0.22)
    words(c, 3.3, 3.9, "one moment: 12 of 36")
    words(c, 10.2, 3.9, "a moment later: 12 of 36")
    way(c, (6.2, 2.2), (7.3, 2.2), color=GREY, width=1.4)
    words(c, 6.7, 0.4, "The share stands still. The molecules do not.")
    for a in ONE & TWO:
        for x0 in (0.6, 7.5):
            c.circle((x0 + (a % 9 + 0.5) * 0.6, 1.0 + (a // 9 + 0.5) * 0.6), 0.28, color=PRICE, width=1.4)


@figure("p8-05-seats-with-sliders", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Three boards of 100 seats at 0.1, 1 and 9 bar for a gas with K of 1 per bar. 9, 50 and 90 seats are taken.")
def sliders(c):
    """P8, Chapter 5, fig:sts-sliders."""
    page(c, FULL, 2.3)
    rng = random.Random(2)
    order = list(range(100))
    rng.shuffle(order)
    for k, (p, m) in enumerate((("0.1 bar", 9), ("1 bar", 50), ("9 bar", 90))):
        x = 0.4 + 4.45 * k
        board(c, x, 1.15, 10, 10, set(order[:m]), 0.36, 0.13)
        words(c, x + 1.8, 5.2, p)
        words(c, x + 1.8, 0.65, f"{m} of 100 seats")


@figure("p8-05-four-assumptions", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Four small pictures. One: each seat takes one molecule. Two: all seats are equal. Three: neighbours do not feel each other. Four: molecules land and leave, and wait "
            "long enough for balance. Under each picture stands where the sentence breaks.")
def four(c):
    """P8, Chapter 5, fig:sts-four-assumptions."""
    page(c, FULL, 2.9)
    head = ("1. One seat, one guest", "2. All seats alike", "3. No talk at the side", "4. Both ways, in balance")
    fails = (("breaks when a second", "layer comes (Chapter 6)"), ("breaks at edges, steps", "and narrow holes"), ("breaks when guests like", "or hinder each other"), ("breaks when a bond", "is too strong to leave"))
    for k in range(4):
        x = 0.1 + 3.36 * k
        card(c, x, 2.0, x + 3.16, 7.2)
        words(c, x + 1.58, 6.8, head[k], size="small")
        s = solid(c, x + 0.25, x + 2.91, 3.0, 5, 0.23, depth=0.6)
        for i in ((0, 1, 2, 3, 4), (1, 3), (1, 2), (0, 2, 3))[k]:
            ball(c, *s[i], 0.23)
        if k == 0:
            ball(c, s[2][0], 4.7, 0.23, sits=False)
            way(c, (s[2][0], 4.4), (s[2][0], 3.75), color=SEAT)
            way(c, (s[2][0] + 0.15, 3.75), (s[2][0] + 0.75, 4.6), color=GREY)
        elif k == 1:
            for i in range(5):
                way(c, (s[i][0], 4.3), (s[i][0], 3.55), color=PULL, width=1.3)
            words(c, x + 1.58, 4.75, "equal hold", color=PULL)
        elif k == 2:
            words(c, (s[1][0] + s[2][0]) / 2, 4.1, "no pull, no push", color=GREY)
        else:
            way(c, (s[1][0], 4.8), (s[1][0], 3.4), color=SEAT, width=1.6)
            way(c, (s[2][0], 3.6), (s[2][0], 5.0), color=GREY, width=1.6)
        for i in (0, 1):
            words(c, x + 1.58, 1.4 - 0.45 * i, fails[k][i], size="small", color=PRICE)


@figure("p8-05-count-the-ways", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="All twenty ways to put three molecules on six seats, drawn as twenty short rows of six circles with three of them full.")
def ways(c):
    """P8, Chapter 5, fig:sts-ways."""
    page(c, FULL, 2.4)
    for k, some in enumerate(combinations(range(6), 3)):
        x, y = 0.4 + 2.6 * (k % 5), 4.9 - 1.0 * (k // 5)
        for i in range(6):
            if i in some:
                ball(c, x + 0.35 * i, y, 0.14)
            else:
                c.circle((x + 0.35 * i, y), 0.14, color=GREY, fill="white", width=0.7)
    words(c, 6.7, 0.75, "three molecules, six seats: 20 ways")


@figure("p8-05-why-always-warm", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left: six molecules fly in all directions. Right: the same six sit in a row. Under the arrow stands: less freedom, so the entropy falls. Below: the process runs, so "
            "heat must go out.")
def always(c):
    """P8, Chapter 5, fig:sts-always-warm."""
    page(c, FULL, 2.4)
    solid(c, 0.3, 4.3, 1.7, 6, 0.22, depth=0.6)
    rng = random.Random(8)
    for x, y in ((0.7, 4.6), (1.5, 3.2), (2.3, 4.9), (2.9, 3.6), (3.8, 4.7), (4.0, 2.9)):
        ball(c, x, y, 0.22, sits=False)
        t = rng.uniform(0, 2 * math.pi)
        way(c, (x + 0.3 * math.cos(t), y + 0.3 * math.sin(t)), (x + 0.8 * math.cos(t), y + 0.8 * math.sin(t)), color=GREY, width=1.0)
    s = solid(c, 9.1, 13.1, 1.7, 6, 0.22, depth=0.6)
    for p in s:
        ball(c, *p, 0.22)
    way(c, (4.8, 3.4), (8.6, 3.4), color=INK, width=2.0)
    words(c, 6.7, 3.85, "less freedom: $\\Delta S < 0$")
    words(c, 6.7, 2.85, "it runs by itself: $\\Delta G < 0$")
    words(c, 6.7, 2.2, "so heat goes out: $\\Delta H < 0$", color=HOT)
    for k in range(3):
        way(c, (10.1 + k, 2.5), (10.1 + k, 3.6), color=HOT, width=1.8)
    words(c, 11.1, 4.0, "heat", color=HOT)
    words(c, 2.3, 0.5, "free in space")
    words(c, 11.1, 0.5, "held on seats")


@figure("p8-05-two-gases-one-board", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="Left a box with 20 molecules, 16 pale green ones and 4 violet ones with a dot. Right a board of 60 seats: 20 green molecules, 25 violet ones, and 15 empty seats.")
def two_gases(c):
    """P8, Chapter 5, fig:sts-two-gases."""
    page(c, FULL, 2.4)
    c.rounded_rect(0.4, 1.1, 5.2, 5.0, 0.1, color=GREY, fill="white", width=0.9, layer=BACK)
    rng = random.Random(6)
    for k in range(20):
        x, y = 0.95 + 0.93 * (k % 5) + rng.uniform(-0.18, 0.18), 1.6 + 0.93 * (k // 5) + rng.uniform(-0.18, 0.18)
        ball(c, x, y, 0.19, sits=False, other=k in (2, 9, 11, 18))
    order = list(range(60))
    rng.shuffle(order)
    board(c, 7.4, 1.1, 10, 6, set(order[:20]), 0.56, 0.21, other=set(order[20:45]))
    words(c, 2.8, 5.45, "in the gas: 80 to 20")
    words(c, 10.2, 5.45, "on the seats: 44 to 56")
    way(c, (5.5, 3.0), (7.1, 3.0), color=GREY, width=1.6)
    words(c, 6.7, 0.5, "violet with a dot: the gas that is held five times as strongly")


@figure("p8-05-swing-the-pressure", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="A bed of grains, two times. On the left the pressure is high: a mixture goes in below, the strongly held gas stays, and the other gas leaves above. On the right the "
            "pressure is low: the held gas leaves the grains and goes out.")
def swing(c):
    """P8, Chapter 5, fig:sts-swing."""
    page(c, FULL, 2.6)
    for k, x in enumerate((1.6, 8.3)):
        c.rounded_rect(x, 1.5, x + 2.0, 5.1, 0.25, color=INK, fill="#F8FAFC", width=1.5, layer=BACK)
        for i in range(8):
            for j in range(4):
                gx, gy = x + 0.3 + 0.44 * j + 0.13 * (i % 2), 1.8 + 0.42 * i
                c.circle((gx, gy), 0.17, color=INK, fill=SOLID, width=0.6)
                if (k == 0 and i < 6) or (k == 1 and (i + j) % 5 == 0):
                    ball(c, gx + 0.17, gy + 0.13, 0.085, other=True)
        words(c, x + 1.0, 5.95 if k else 6.25, ("\\textbf{high pressure: fill}", "\\textbf{low pressure: empty}")[k])
    way(c, (2.6, 0.7), (2.6, 1.4), color=INK, width=2.0)
    words(c, 2.6, 0.35, "mixture in")
    way(c, (2.6, 5.2), (2.6, 5.9), color=SEAT, width=2.0)
    words(c, 2.9, 5.6, "weakly held gas out", pos="right", color=SEAT)
    way(c, (9.3, 1.4), (9.3, 0.7), color=OTHER, width=2.0)
    words(c, 9.3, 0.35, "strongly held gas out", color=OTHER)
    lines(c, 3.95, 3.7, ["grains hold it,", "until they are full"], color=GREY)
    lines(c, 10.6, 3.7, ["ready for", "the next turn"], color=GREY)
    way(c, (6.0, 2.4), (7.9, 2.4), color=GREY, width=1.4)


@figure("p8-05-strong-seats-first", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="The surface of a solid with a flat part, a step and a narrow hole. A molecule in the hole touches walls on three sides, one at the step on two sides, one on the flat "
            "part on one side.")
def strong(c):
    """P8, Chapter 5, fig:sts-strong-first."""
    page(c, FULL, 2.3)
    r, y = 0.36, 2.7
    top = [(0.4, y), (4.2, y), (4.2, y + 0.95), (8.6, y + 0.95), (8.6, y - 0.9), (8.6 + 2 * r + 0.06, y - 0.9), (8.6 + 2 * r + 0.06, y + 0.95), (13.0, y + 0.95)]
    c.polygon([*top, (13.0, 1.1), (0.4, 1.1)], fill=SOLID, color=None, layer=FILL)
    c.path(top, color=INK, width=1.3)
    hole = 8.6 + r + 0.03
    ball(c, 1.6, y + r, r)
    ball(c, 4.2 - r, y + r, r)
    ball(c, hole, y - 0.9 + r, r)
    for (x, z), n, s in (((1.6, y + 1.4), 1, "one wall"), ((3.4, y + 2.2), 2, "two walls"), ((hole, y + 1.7), 3, "three walls and more")):
        words(c, x, z, s, color=PULL)
        words(c, x, z + 0.45, ("weak seat", "better seat", "best seat")[n - 1])
    c.segment((3.75, y + 1.95), (4.2 - r, y + 2 * r + 0.06), color=PULL, width=0.8)
    words(c, 6.7, 0.5, "The molecules take the best seats first. The heat falls while the solid fills.")


@figure("p8-05-weak-hold-or-bond", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with two columns, weak hold and real bond, and five rows: what holds, how much heat, how many layers, does it leave again, and which partners.")
def table(c):
    """P8, Chapter 5, fig:sts-weak-or-bond."""
    page(c, FULL, 2.9)
    words(c, 6.0, 6.95, "\\textbf{weak hold} (physisorption)", color=PULL)
    words(c, 10.7, 6.95, "\\textbf{real bond} (chemisorption)", color=PRICE)
    rows = (("What holds?", "forces between molecules", "shared electrons"), ("How much heat?", "butane on carbon: 31 kJ/mol", "the size of a bond energy"), ("How many layers?", "more can follow", "one"),
            ("Does it leave?", "when the pressure falls", "only when it is hot, or never"), ("With whom?", "every gas, when it is cold", "only with fitting partners"))
    for k, row in enumerate(rows):
        y = 5.95 - 1.2 * k
        c.polygon([(0.1, y - 0.5), (13.35, y - 0.5), (13.35, y + 0.5), (0.1, y + 0.5)], fill="#F3F4F6" if k % 2 == 0 else "white", color=None, layer=BACK)
        words(c, 0.3, y, row[0], pos="right")
        words(c, 6.0, y, row[1])
        words(c, 10.7, y, row[2])


@figure("p8-05-from-seats-to-rates", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Three pictures in a row. A molecule sits. It changes on its seat. The product leaves. Below: the rate is k times theta, when the change is the slow step.")
def rates(c):
    """P8, Chapter 5, fig:sts-to-rates."""
    page(c, FULL, 2.2)
    for k, x in enumerate((0.4, 5.0, 9.6)):
        s = solid(c, x, x + 3.4, 2.3, 4, 0.28, depth=0.7)
        ball(c, *s[0], 0.28)
        if k == 0:
            ball(c, *s[2], 0.28)
        elif k == 1:
            ball(c, *s[2], 0.28, other=True)
        else:
            ball(c, s[2][0] + 0.4, 4.4, 0.28, sits=False, other=True)
            way(c, (s[2][0], 2.75), (s[2][0] + 0.32, 4.0), color=GREY, width=1.6)
        words(c, x + 1.7, 1.15, ("it sits", "it changes on its seat", "the product leaves")[k])
        if k < 2:
            way(c, (x + 3.6, 2.5), (x + 4.4, 2.5), color=INK, width=1.6)
    words(c, 6.7, 0.4, "When the change is the slow step, the rate is $k\\,\\theta$ and not $k\\,p$.")


@figure("p8-05-history-langmuir", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="A line of time with four marks. 1909: Langmuir begins in a laboratory of the lamp industry. The gas in a hot bulb disappears. 1918: the paper with the law. 1932: the "
            "Nobel lecture. Below stands the question that leads from one to the next.")
def history(c):
    """P8, Chapter 5, fig:sts-history."""
    page(c, FULL, 2.4)
    marks = ((1909, "1909", "begins in a laboratory", "of the lamp industry"), (1912.8, "the years after", "tiny amounts of gas", "vanish in hot bulbs"), (1918, "1918", "a paper", "with the simple law"),
             (1932, "1932", "Nobel lecture:", "``Surface Chemistry''"))
    xs = (1.7, 5.0, 8.4, 11.7)
    way(c, (0.3, 3.0), (13.2, 3.0), color=INK, width=1.6)
    for x, (_, y, a, b) in zip(xs, marks, strict=True):
        c.circle((x, 3.0), 0.13, color=INK, fill=SEAT, width=1.0)
        words(c, x, 3.6, "\\textbf{" + y + "}")
        words(c, x, 2.35, a)
        words(c, x, 1.9, b)
    words(c, 6.7, 5.0, "A question about a lamp became a law about every surface.")
    words(c, 6.7, 0.8, "The distances on the line are not to scale.", color=GREY)


@figure("p8-05-error-full-and-still", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two pictures of a full row of seats. The left one, crossed out, has a lid on it. The right one has an arrow in and an arrow out at many seats.")
def still(c):
    """P8, Chapter 5, fig:sts-error-still."""
    page(c, FULL, 2.2)
    for k, x in enumerate((0.5, 7.4)):
        s = solid(c, x, x + 5.5, 1.8, 8, 0.27, depth=0.7)
        for p in s:
            ball(c, *p, 0.27)
        if k == 0:
            c.polygon([(x, 2.45), (x + 5.5, 2.45), (x + 5.5, 2.75), (x, 2.75)], fill="#9CA3AF", color=INK, width=1.0)
            words(c, x + 2.75, 3.3, "full, so nothing moves", color=GREY)
            c.segment((x + 0.4, 1.0), (x + 5.1, 3.9), color=HOT, width=2.2)
        else:
            for i in (0, 2, 5, 7):
                way(c, (s[i][0] - 0.12, 3.5), (s[i][0] - 0.12, 2.35), color=SEAT, width=1.4)
                way(c, (s[i][0] + 0.14, 2.35), (s[i][0] + 0.14, 3.5), color=GREY, width=1.4)
            words(c, x + 2.75, 4.0, "full, and as many leave as land")
        words(c, x + 2.75, 0.55, ("wrong", "right")[k], color=(HOT, SEAT)[k])


@figure("p8-05-lab-coins", size=(FULL, 2.9), aspect="auto", kind="apparatus",
        alt="A board of six times six fields with numbers from 1 to 6 on two sides. Eight coins lie on fields. Beside it a pile of twelve coins, two dice, a sheet with a table, "
            "and a cup with a lid for the coins after the game.")
def coins(c):
    """P8, Chapter 5, fig:sts-lab-board."""
    page(c, FULL, 2.9)
    x0, y0, a = 0.9, 0.8, 0.95
    taken = {1, 5, 8, 15, 19, 22, 28, 33}
    for k in range(36):
        x, y = x0 + a * (k % 6), y0 + a * (k // 6)
        c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], color=INK, fill="white", width=0.8, layer=BACK)
        if k in taken:
            c.circle((x + a / 2, y + a / 2), 0.34, color=INK, fill="#FCD34D", width=1.1)
            c.circle((x + a / 2, y + a / 2), 0.25, color=PRICE, width=0.6)
    for k in range(6):
        words(c, x0 + a * (k + 0.5), y0 - 0.35, str(k + 1))
        words(c, x0 - 0.35, y0 + a * (k + 0.5), str(k + 1))
    for k in range(12):
        x, y = 7.6 + 0.75 * (k % 4), 5.2 + 0.62 * (k // 4)
        c.circle((x, y), 0.29, color=INK, fill="#FCD34D", width=1.0)
    words(c, 8.7, 4.55, "12 coins are still gas")
    for k, dots in enumerate((((0, 0), (0.17, 0.17), (-0.17, -0.17)), ((-0.17, -0.17), (0.17, 0.17), (-0.17, 0.17), (0.17, -0.17)))):
        x = 11.7 + 1.0 * k
        c.rounded_rect(x - 0.36, 5.4, x + 0.36, 6.12, 0.1, color=INK, fill="white", width=1.1)
        for u, v in dots:
            c.circle((x + u, 5.76 + v), 0.055, color=None, fill=INK)
    words(c, 12.2, 4.55, "two dice")
    card(c, 7.3, 0.6, 10.9, 3.8)
    for k, s in enumerate(("round \\quad on the board", "1 \\quad \\quad ....", "2 \\quad \\quad ....", "3 \\quad \\quad ....", "and so on")):
        words(c, 7.5, 3.45 - 0.6 * k, s, pos="right")
    card(c, 11.4, 1.1, 13.1, 3.0, fill="#F3F4F6")
    lines(c, 11.6, 2.6, ["cup with a", "lid: count", "the coins"])


@figure("p8-05-problem-canister", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A closed case with 1 kilogram of carbon grains. 4 moles of butane go in as a gas. The heat of adsorption is 31.6 kilojoules per mole. The question: how much warmer does "
            "the carbon get when no heat leaves?")
def canister(c):
    """P8, Chapter 5, fig:sts-problem-canister."""
    page(c, FULL, 2.2)
    c.rounded_rect(4.3, 1.2, 9.1, 3.6, 0.25, color=INK, fill="#F8FAFC", width=1.7, layer=BACK)
    for i in range(6):
        for j in range(13):
            c.circle((4.65 + 0.33 * j + 0.16 * (i % 2), 1.45 + 0.36 * i), 0.15, color=INK, fill="#4B5563", width=0.5)
    way(c, (2.6, 2.4), (4.2, 2.4), color=SEAT, width=2.4)
    lines(c, 0.3, 2.65, ["4 mol of butane,", "as a gas"])
    words(c, 6.7, 4.2, "1.0 kg of carbon, $c_p = 1.0$ kJ/(kg K), chosen")
    words(c, 6.7, 0.6, "a sum on paper, and no device for a reader", color=GREY)
    lines(c, 9.6, 2.85, ["$q_\\mathrm{st} = 31.6$ kJ/mol", "no heat gets out", "how warm?"], color=HOT)


@figure("p8-05-summary-seats", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Five cards. Land and leave: two rates. Half: at the pressure 1 over K. Heat: falls while the best seats fill. Compete: the share goes with K times p. Check: look at what "
            "is left over.")
def summary(c):
    """P8, Chapter 5, fig:sts-summary."""
    page(c, FULL, 2.7)
    heads = ("land and leave", "half", "heat", "compete", "check")
    below = (("two rates,", "one balance"), ("at $p = 1/K$,", "full never"), ("best seats", "fill first"), ("share goes", "with $K p$"), ("look at what", "is left over"))
    for k in range(5):
        x = 0.1 + 2.68 * k
        card(c, x, 0.3, x + 2.5, 6.5)
        words(c, x + 1.25, 6.05, "\\textbf{" + heads[k] + "}")
        for i in (0, 1):
            words(c, x + 1.25, 1.25 - 0.45 * i, below[k][i])
        if k == 0:
            s = solid(c, x + 0.25, x + 2.25, 2.4, 4, 0.2, depth=0.5)
            for i in (0, 3):
                ball(c, *s[i], 0.2)
            way(c, (s[1][0], 4.6), (s[1][0], 2.9), color=SEAT, width=1.6)
            way(c, (s[2][0], 2.9), (s[2][0], 4.6), color=GREY, width=1.6)
        elif k == 3:
            board(c, x + 0.33, 2.2, 4, 6, {2, 7, 12, 17, 20}, 0.46, 0.17, other={0, 3, 5, 6, 9, 11, 13, 14, 18, 19, 22})
        else:
            f = Plot(c, (x + 0.35, 2.1, x + 2.25, 4.9), (0, 5), (0, 1) if k != 4 else (-1, 1))
            f.axes()
            if k == 1:
                f.curve(theta, color=SEAT, width=1.8)
                f.level(0.5, 0, 1, width=0.7)
                f.upright(1, 0, 0.5, width=0.7)
                c.point(f.at(1, 0.5), color=INK, r=2.2)
            elif k == 2:
                f.curve(lambda u: 0.85 - 0.45 / (1 + np.exp(-2 * (u - 3))), color=HOT, width=1.8)
                f.level(0.25, color=GREY, width=0.8)
            else:
                f.level(0, color=GREY, width=0.8, dash="solid")
                u = np.linspace(0.3, 4.7, 12)
                f.dots(u, 0.3 * (u - 2.5) ** 2 - 0.6, r=1.6)
