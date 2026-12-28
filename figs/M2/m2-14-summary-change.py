"""M2, Chapter 14, fig:flp-summary. Six small pictures: two forms, turn, break, voltage, twin, tough."""

from _m2_14 import (
    BACK,
    BAD,
    COLD,
    FILL,
    FULL,
    HOT,
    MAIN,
    MARK,
    SECOND,
    arrow,
    card,
    crack,
    figure,
    lean,
    math,
    page,
    pl,
    say,
    tint,
)  # fmt: skip


@figure("m2-14-summary-change", size=(FULL, 3.6), kind="drawing",
        alt="Six small pictures. Two forms: two Gibbs lines that cross. Turn: tilted squares become straight. Break: a net of squares becomes a net of six-rings. Voltage: a pressed plate with plus "
            "and minus. Twin: two nets that lean to opposite sides of a red row. Tough: a crack that ends between grown grains.")
def summary(c):
    page(c, FULL, 3.6)
    names = ("who wins", "a turn", "a break", "a voltage", "a twin", "tough")
    boxes = [(0.2 + 4.45 * (k % 3), 4.7 if k < 3 else 0.2, 4.4 + 4.45 * (k % 3), 8.95 if k < 3 else 4.45) for k in range(6)]
    for b, words in zip(boxes, names, strict=True):
        card(c, *b, r=0.1)
        say(c, (b[0] + b[2]) / 2, b[3] - 0.4, words)
    f = pl.Frame(c, (0, 10), (0, 10), box=(0.75, 5.5, 4.0, 8.0))
    c.path([f(0, 0), f(10.3, 0)], color="ink", width=0.9, arrow="->")
    c.path([f(0, 0), f(0, 10.3)], color="ink", width=0.9, arrow="->")
    c.path([f(0, 7.5), f(5, 5.6)], color=COLD, width=2.0)
    c.path([f(5, 5.6), f(10, 3.7)], color=COLD, width=1.1, dash="dashed")
    c.path([f(1, 9.6), f(5, 5.6)], color=HOT, width=1.1, dash="dashed")
    c.path([f(5, 5.6), f(10, 0.6)], color=HOT, width=2.0)
    say(c, 2.3, 5.1, "temperature")
    lean(c, 5.15, 6.1, 3, 3, 0.36, 16)
    arrow(c, (6.5, 6.6), (6.95, 6.6))
    lean(c, 7.35, 6.08, 3, 3, 0.36, 0, ink=HOT)
    say(c, 6.75, 5.1, "quick, small, both ways")
    for i in range(4):
        for j in range(4):
            x, y = 9.5 + 0.42 * i, 5.85 + 0.42 * j
            if i < 3:
                c.segment((x, y), (x + 0.42, y), color=COLD, width=1.1, layer=BACK)
            if j < 3:
                c.segment((x, y), (x, y + 0.42), color=COLD, width=1.1, layer=BACK)
            c.circle((x, y), 0.07, color="ink", width=0.4, fill=COLD, layer=MARK)
    arrow(c, (10.95, 6.48), (11.35, 6.48))
    r = 0.38
    for x, y in ((11.95, 6.1), (11.95 + r * math.sqrt(3), 6.1), (11.95 + r * math.sqrt(3) / 2, 6.1 + 1.5 * r)):
        ring = [(x + r * math.sin(math.radians(60 * k)), y + r * math.cos(math.radians(60 * k))) for k in range(6)]
        c.polygon(ring, color=HOT, width=1.1, fill=None, layer=BACK)
        for p in ring:
            c.circle(p, 0.07, color="ink", width=0.4, fill=HOT, layer=MARK)
    say(c, 11.2, 5.1, "slow, needs a start")
    c.rounded_rect(1.35, 1.6, 3.25, 2.7, 0.04, color="ink", width=0.9, fill=tint(COLD, 0.8), layer=FILL)
    arrow(c, (0.55, 2.15), (1.25, 2.15))
    arrow(c, (4.05, 2.15), (3.35, 2.15))
    for y in (1.85, 2.15, 2.45):
        say(c, 1.55, y, "$+$", color=BAD)
        say(c, 3.05, y, "$-$", color=COLD)
    say(c, 2.3, 0.65, "only without a centre")
    u, s, x0, y0 = 0.42, 0.24, 5.4, 1.25
    for j in range(4):
        for i in range(4):
            ink = SECOND if j < 2 else COLD
            pts = [(x0 + u * (a + s * abs(b - 2)), y0 + u * b) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            c.polygon(pts, color=ink, width=0.8, fill=tint(ink, 0.8), layer=BACK)
    c.segment((5.1, y0 + 2 * u), (7.6, y0 + 2 * u), color=BAD, width=2.0, layer=MARK)
    say(c, 7.7, y0 + 2 * u, "shared", pos="right", color=BAD)
    say(c, 6.75, 0.65, "both ways at once")
    crack(c, [(9.3, 2.1), (9.8, 2.18), (10.3, 2.06), (10.9, 2.15), (11.4, 2.1)], wide=0.07)
    for k, (x, y) in enumerate(((9.7, 2.75), (10.4, 2.7), (11.1, 2.75), (11.8, 2.45), (9.7, 1.5), (10.4, 1.5), (11.05, 1.4), (11.8, 1.75), (12.5, 2.8), (12.5, 1.5), (12.75, 2.15))):
        near = k < 8
        w = 0.27 if near else 0.21
        c.polygon([(x - w, y - w), (x + w, y - w), (x + w, y + w), (x - w, y + w)] if not near else [(x - w - 0.06, y - w), (x + w - 0.06, y - w), (x + w + 0.06, y + w), (x - w + 0.06, y + w)],
                  color="ink", width=0.8, fill=tint(COLD if near else HOT, 0.6), layer=MAIN)
    say(c, 11.2, 0.65, "grains that grow at a crack")
