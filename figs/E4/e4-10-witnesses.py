"""E4, Chapter 10: who can say when oxygen came. Red beds after Shawwa 2024, old grains after the encyclopedia, sulfur after Farquhar 2000,
the borders of the signal after Crockford 2026."""

from _e4_rbd import (
    BACK,
    BAD,
    BLACK,
    FILL,
    FULL,
    GREY,
    INK,
    MARK,
    MELT,
    OXYGEN,
    PALE,
    RED,
    SULFUR,
    Plot,
    ball,
    blob,
    bold,
    card,
    figure,
    lines,
    page,
    rect,
    tint,
    way,
    words,
)

T0, T1, X0, X1 = 2800, 2000, 3.9, 13.1


def at(t):
    """The place of a time, in centimetres."""
    return X0 + (X1 - X0) * (T0 - t) / (T0 - T1)


def clock(c, y, high):
    """The axis of time with thin lines up to the height high."""
    for t in range(2800, 1999, -100):
        c.segment((at(t), y), (at(t), high), color=PALE, width=0.6, layer=BACK)
        c.segment((at(t), y), (at(t), y - 0.12), width=0.8)
        if t % 200 == 0:
            words(c, at(t), y - 0.42, str(t), size="footnotesize", tick=True)
    c.segment((X0, y), (X1, y), width=1.2)
    words(c, (X0 + X1) / 2, y - 1.0, "millions of years ago")


@figure("e4-10-three-witnesses", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three rows over a time axis from 2800 to 2000 million years ago. Red beds: white before about 2300, red after it. Old grains: black until about 2400, white after it. Sulfur signal: black until 2450, grey from 2450 to 2090, red after it.")
def three_witnesses(c):
    """E4, Chapter 10, fig:rbd-three-witnesses."""
    page(c, FULL, 2.8)
    clock(c, 1.6, 6.6)
    rows = (("red beds", "oldest: about 2300", 5.7, None, None, 2300), ("old grains", "last ones: about 2400", 4.2, 2400, None, None), ("sulfur signal", "ends from 2450 to 2090", 2.7, 2450, (2450, 2090), 2090))
    for name, note, y, dark, grey, red in rows:
        rect(c, X0, y - 0.4, X1, y + 0.4, color=INK, fill="white", width=1.0)
        if dark:
            rect(c, X0, y - 0.4, at(dark), y + 0.4, fill=tint(BLACK, 0.1))
            words(c, (X0 + at(dark)) / 2, y, "little oxygen", color="white")
        if grey:
            rect(c, at(grey[0]), y - 0.4, at(grey[1]), y + 0.4, fill=tint(GREY, 0.55))
            words(c, (at(grey[0]) + at(grey[1])) / 2, y, "somewhere here")
        if red:
            rect(c, at(red), y - 0.4, X1, y + 0.4, fill=tint(RED, 0.3))
            words(c, (at(red) + X1) / 2, y, "oxygen" if red == 2300 else "", color=INK)
        bold(c, 0.1, y + 0.25, name, pos="right")
        words(c, 0.1, y - 0.25, note, pos="right", color=GREY, size="footnotesize")
    words(c, (X0 + at(2300)) / 2, 5.7, "says nothing", color=GREY)
    words(c, (at(2400) + X1) / 2, 4.2, "says nothing", color=GREY)


@figure("e4-10-sulfur-without-a-shield", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Two panels. Left, air without ozone: hard ultraviolet light reaches the lower air and splits sulfur dioxide from a volcano. Two kinds of sulfur come down by different ways, and the rule of masses is broken. Right, air with ozone: the light stops at a layer of ozone, the sulfur dioxide is not split, and the rule holds.")
def shield(c):
    """E4, Chapter 10, fig:rbd-sulfur."""
    page(c, FULL, 3.0)
    for k, name in enumerate(("without ozone", "with ozone")):
        x = 0.15 + 6.8 * k
        card(c, x, 1.0, x + 6.35, 6.7, color=PALE, fill="white", width=1.0)
        bold(c, x + 3.17, 7.1, name)
        c.polygon([(x + 0.05, 1.05), (x + 0.6, 1.4), (x + 1.35, 2.7), (x + 1.75, 2.7), (x + 2.5, 1.4), (x + 6.3, 1.3), (x + 6.3, 1.05)], fill=tint(GREY, 0.45), color=INK, width=1.0, layer=FILL)
        way(c, (x + 1.55, 2.8), (x + 1.9, 3.35), color=SULFUR)
        ball(c, x + 2.35, 3.7, 0.5, SULFUR, "SO$_2$", k=0.75)
        for j in range(3):
            u = x + 2.4 + 0.9 * j
            way(c, (u, 6.55), (u, 5.65 if k else 4.45), color=MELT)
        words(c, x + 1.9, 6.1, "hard UV", pos="left", color=MELT)
        if k:
            rect(c, x + 0.1, 5.1, x + 6.25, 5.55, color=OXYGEN, fill=tint(OXYGEN, 0.8))
            words(c, x + 3.17, 5.32, "ozone, O$_3$", color=OXYGEN)
            way(c, (x + 2.9, 3.4), (x + 4.4, 1.6), color=SULFUR)
            lines(c, x + 3.95, 3.3, ["one way down,", "by mass"])
            words(c, x + 3.17, 0.5, "the rule of masses holds")
        else:
            way(c, (x + 2.95, 3.75), (x + 4.0, 3.75), color=MELT)
            for u, t in ((4.5, "S$_8$"), (5.65, "SO$_4^{2-}$")):
                way(c, (x + u, 2.95), (x + u, 1.5), color=SULFUR)
            ball(c, x + 4.5, 3.6, 0.45, SULFUR, "S$_8$", k=0.55)
            ball(c, x + 5.6, 3.6, 0.52, BAD, "SO$_4^{2-}$", k=0.8, size="footnotesize")
            words(c, x + 3.17, 0.5, "the rule of masses is broken")


@figure("e4-10-air-in-steps", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Oxygen in the air as a share of today's, from 10 to the minus 8 to 1, against time from 2800 to 2000 million years ago. Before about 2500 a box below the border of the sulfur signal, which lies between 10 to the minus 7 and 10 to the minus 5. After about 2220 a box above 10 to the minus 5, by the ozone argument above 10 to the minus 4 to 10 to the minus 3, and open at its upper end. Between them a span in which oxygen came and perhaps went.")
def steps(c):
    """E4, Chapter 10, fig:rbd-air-in-steps."""
    page(c, FULL, 3.2)
    p = Plot(c, (1.4, 1.45, 13.0, 7.2), (-2800, -2000), (-8.6, 0.4))
    p.axes(ylabel="share of the oxygen of today")
    for t in range(2800, 1999, -200):
        x, y = p.at(-t, -8.6)
        c.segment((x, y), (x, y - 0.12), width=0.8)
        words(c, x, y - 0.42, str(t), size="footnotesize", tick=True)
    for e in range(-8, 1, 2):
        x, y = p.at(-2800, e)
        c.segment((x, y), (x - 0.12, y), width=0.8)
        words(c, x - 0.22, y, rf"10$^{{{e}}}$" if e else "1", size="footnotesize", pos="left", tick=True)
    words(c, 7.2, 0.4, "millions of years ago")
    box = lambda a, b, lo, hi, color, k: rect(c, *p.at(-a, lo), *p.at(-b, hi), color=None, fill=tint(color, k))  # noqa: E731
    box(2800, 2000, -7, -5, SULFUR, 0.8)
    box(2800, 2500, -8.6, -7, BLACK, 0.45)
    box(2800, 2500, -7, -5, BLACK, 0.7)
    box(2220, 2000, -5, -4, OXYGEN, 0.85)
    box(2220, 2000, -4, -3, OXYGEN, 0.7)
    box(2220, 2000, -3, 0, OXYGEN, 0.45)
    p.line((-2800, -5), (-2000, -5), color=SULFUR, width=1.0, dash="dashed")
    p.line((-2800, -7), (-2000, -7), color=SULFUR, width=1.0, dash="dashed")
    p.text(-2110, -3.55, "ozone", size="footnotesize")
    p.text(-2360, -6, "here the signal ends")
    p.text(-2650, -7.8, "before: below")
    p.text(-2110, -1.6, "after: above")
    c.arrow(p.at(-2110, -1.0), p.at(-2110, 0.2), color=INK, width=1.4)
    lines(c, *p.at(-2360, -2.6), ["oxygen comes,", "perhaps goes,", "and comes again"], pos="center")
    p.text(-2650, -1.6, "boxes, not a curve", color=GREY)


@figure("e4-10-check-which-witness", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Four cards. 1: a red bed that formed on land 2700 million years ago. 2: round grains of pyrite in river sand of 2250 million years. 3: the sulfur signal at 2200 million years, in a sand made of older stones. 4: in one small region of old stones nobody found a red bed.")
def which_witness(c):
    """E4, Chapter 10, fig:rbd-check-which-witness."""
    page(c, FULL, 2.8)
    cards = ((RED, "red bed on land", "2700 million years"), (SULFUR, "round pyrite in river sand", "2250 million years"), (BAD, "sulfur signal, 2200 million years", "in sand from older stones"), (GREY, "no red bed found", "in one small region"))
    for k, (color, a, b) in enumerate(cards):
        x, y = 0.15 + 6.7 * (k % 2), 3.7 - 3.35 * (k // 2)
        card(c, x, y, x + 6.45, y + 3.1, color=color, fill="white", width=1.2)
        bold(c, x + 0.35, y + 2.65, str(k + 1))
        for j in range(4):
            if k == 0:
                rect(c, x + 1.6, y + 1.35 + 0.35 * j, x + 4.85, y + 1.7 + 0.35 * j, color=None, fill=tint(RED, 0.2 if j % 2 else 0.4))
            elif k == 1:
                ball(c, x + 1.9 + 0.88 * j, y + 2.0 + 0.2 * (j % 2), 0.36, SULFUR, k=0.35)
            elif k == 2:
                c.polygon(blob(x + 1.9 + 0.88 * j, y + 2.0 + 0.15 * (j % 2), 0.45, 30 + j), fill=tint(GREY, 0.4), color=INK, width=1.0, layer=FILL)
                words(c, x + 1.9 + 0.88 * j, y + 2.0 + 0.15 * (j % 2), "S", size="footnotesize")
            else:
                rect(c, x + 1.6, y + 1.35 + 0.35 * j, x + 4.85, y + 1.7 + 0.35 * j, color=None, fill=tint(GREY, 0.35 if j % 2 else 0.6))
        if k == 3:
            c.circle((x + 3.2, y + 2.05), 0.45, color=INK, width=1.6, layer=MARK)
            c.segment((x + 3.52, y + 1.73), (x + 4.0, y + 1.25), width=2.2, layer=MARK)
        words(c, x + 3.22, y + 0.95, a)
        words(c, x + 3.22, y + 0.4, b, color=GREY)
