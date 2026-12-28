"""P10, Chapter 4: a detective and a random curve, three charts with the mean 9, ten laboratories, and the way of a number for the summary."""

from _p10_04 import *


@figure("p10-04-error-every-wiggle-has-a-cause", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="A detective with a hat and a magnifying glass stands before a wall with a ragged curve. A note hangs at each of four peaks: it rained; the lift; the cat; full moon. The curve is made of simulated counts with a mean of 9.")
def detective(c):
    page(c, FULL, 3.0)
    rng = random.Random(12)
    rows = []
    for _ in range(44):
        t, n = -math.log(1 - rng.random()), 0
        while t <= 9:
            n, t = n + 1, t - math.log(1 - rng.random())
        rows.append(n)
    rect(c, 3.3, 0.85, 12.75, 6.75, colour=GREY, width=1.2, fill=tint(STONE, 0.86), layer=BACK)
    at = plot(c, (3.9, 1.5, 12.2, 4.9), (0, 45), (0, 20), (), (), "", "")
    line(c, at, [(k + 1, v) for k, v in enumerate(rows)], colour=COUNT, width=1.4)
    c.segment(at(0, 9), at(45, 9), color=GREY, width=0.9, dash="dashed")
    tops = []
    for a, b in ((0, 11), (11, 22), (22, 33), (33, 44)):
        k = max(range(a, b), key=lambda i: rows[i])
        tops.append((k + 1, rows[k]))
    for (k, v), w, x in zip(tops, ("it rained", "the lift", "the cat", "full moon"), (4.95, 7.15, 9.35, 11.55), strict=True):
        px, py = at(k, v)
        c.path([(x, 5.6), (px, py + 0.12)], color=WRONG, width=1.0)
        rect(c, x - 0.95, 5.6, x + 0.95, 6.3, colour="#B08900", width=0.9, fill="#FDF0B3", layer=MARK)
        words(c, x, 5.95, w)
        c.circle((x, 6.25), 0.07, fill=WRONG, color=WRONG, width=0.5, layer=LABEL)
        c.circle((px, py), 0.12, color=WRONG, width=1.2, layer=MARK)
    coat, skin = "#7A6650", "#E8C39E"
    c.path([(0.75, 0.85), (0.95, 3.2), (1.3, 3.65), (1.9, 3.65), (2.25, 3.2), (2.45, 0.85)], closed=True, color=LINE, width=1.2, fill=coat, layer=FILL)
    c.segment((1.6, 0.85), (1.6, 3.1), color=LINE, width=0.9)
    c.circle((1.6, 4.2), 0.52, fill=skin, color=LINE, width=1.1, layer=FILL)
    c.path([(0.85, 4.45), (2.4, 4.45), (2.4, 4.58), (2.08, 4.62), (1.98, 5.15), (1.22, 5.15), (1.12, 4.62), (0.85, 4.58)], closed=True, color=LINE, width=1.1, fill=coat, layer=MARK)
    c.circle((1.88, 4.2), 0.045, fill="ink", color="ink", width=0.4, layer=MARK)
    c.path([(1.8, 3.93), (2.0, 3.97)], color="ink", width=1.0, layer=MARK)
    c.path([(2.15, 3.1), (2.9, 2.75), (3.35, 3.05)], color=coat, width=6.0, layer=MARK)
    c.segment((3.35, 3.05), (3.75, 3.4), color=LINE, width=3.0, layer=MARK)
    c.circle((4.1, 3.72), 0.5, color=LINE, width=2.6, layer=MARK)
    says(c, 12.55, 1.18, "simulated with one steady mean of 9")
    assert abs(sum(rows) / 44 - 9) < 1.0


@figure("p10-04-problem-three-charts", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three bar charts with the letters P, Q and R, each with a mean of 9 clicks. P is a narrow hill from 6 to 12. Q is one hill with most of its bars from 6 to 12 and tails from 2 to 18. R has two hills, with tops near 4 and 14, and little between them.")
def three(c):
    page(c, FULL, 2.6)
    narrow = [math.exp(-((n - 9) ** 2) / 2) for n in range(32)]
    s = sum(narrow)
    charts = {"P": [v / s for v in narrow], "Q": [chance(n, 9) for n in range(32)], "R": [(chance(n, 4) + chance(n, 14)) / 2 for n in range(32)]}
    for k, (w, v) in enumerate(charts.items()):
        assert abs(sum(n * p for n, p in enumerate(v)) - 9) < 0.06
        x0 = 1.25 + 4.1 * k
        at = plot(c, (x0, 1.3, x0 + 3.3, 5.3), (-0.8, 24.5), (0, 420), (0, 5, 10, 15, 20), (0, 100, 200, 300, 400) if k == 0 else (), "clicks in a minute", "minutes" if k == 0 else "")
        bars(c, at, [(n, 1000 * p) for n, p in enumerate(v) if 1000 * p > 0.5], wide=0.86)
        words(c, x0 + 2.9, 4.9, w)
    says(c, 12.75, 6.2, "model, computed for 1000 minutes")


@figure("p10-04-problem-ten-laboratories", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Net counts of ten laboratories, invented, with bars as long as the root of each count: 396, 412, 381, 407, 423, 389, 402, 415, 371 and 478.")
def ten(c):
    page(c, FULL, 2.4)
    rows = (396, 412, 381, 407, 423, 389, 402, 415, 371, 478)
    assert sum(rows[:9]) == 3596
    at = plot(c, (1.4, 1.3, 12.4, 5.0), (0.3, 10.7), (340, 510), range(1, 11), (350, 400, 450, 500), "laboratory", "net count")
    for k, v in enumerate(rows):
        doubt(c, at, k + 1, v, math.sqrt(v), colour=COUNT, width=1.5)
        ring(c, *at(k + 1, v), colour=COUNT, r=0.1)
    says(c, 12.75, 5.6, "invented")


@figure("p10-04-summary-count-with-its-doubt", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Five cards joined by arrows. Count: 1250 clicks in 10 minutes. Doubt: plus or minus 35, the root. Net rate: 125 minus 15 is 110 plus or minus 4 per minute. Line: is the net count above the critical level, 91 clicks? Activity: divide by the efficiency, here 0.10, and by 60: 18.3 plus or minus 0.6 becquerels.")
def way(c):
    page(c, FULL, 2.7)
    n, t, b, tb, eff = 1250, 10, 300, 20, 0.10
    net, u = n / t - b / tb, math.sqrt(n / t**2 + b / tb**2)
    act, ua = net / (60 * eff), u / (60 * eff)
    assert (round(net), round(u, 1), round(act, 1), round(ua, 1)) == (110, 3.6, 18.3, 0.6) and round(math.sqrt(n)) == 35
    cards = [("the clicks", ["1250", "in 10 minutes"], COUNT), ("their doubt", [r"$\sqrt{1250} = 35$", "the root"], COUNT), ("less background", [r"$125 - 15 = 110$", r"$\pm\,3.6$ a minute"], STONE),
             ("the two lines", [r"$L_\mathrm{C}$: is it there?", r"$L_\mathrm{D}$: could I miss it?"], WRONG), ("becquerels", [r"$18.3 \pm 0.6$ Bq", "if one in ten is seen"], SAMPLE)]
    spots = [(0.3, 3.7), (4.65, 3.7), (9.0, 3.7), (6.85, 0.6), (2.5, 0.6)]
    for (title, body, colour), (x, y) in zip(cards, spots, strict=True):
        panel(c, x, y, x + 3.75, y + 2.15, title, colour)
        words(c, x + 1.87, y + 0.8, body, line=0.5)
    arrow(c, 4.1, 4.75, 4.6, 4.75, colour=LINE, width=1.8)
    arrow(c, 8.45, 4.75, 8.95, 4.75, colour=LINE, width=1.8)
    arrow(c, 11.2, 3.65, 10.2, 2.8, colour=LINE, width=1.8)
    arrow(c, 6.8, 1.65, 6.3, 1.65, colour=LINE, width=1.8)
    says(c, 12.75, 6.35, "invented")
