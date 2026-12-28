"""M3, Chapter 7, Section 5 and the home lab: a finger over the stripes of a screen, sheets of paper, five things over a screen, a glove, and the sheet for the lab."""

from _m3_07 import *


def glass(c, x0, x1, y0, y1, word=None):
    slab(c, x0, y0, x1, y1, GLASS, 0.86)
    if word:
        words(c, x1 - 0.15, (y0 + y1) / 2, word, pos="left", gap=0)


@figure("m3-07-finger-steals-a-field", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A cut through the glass of a screen, twice. On the left five field lines go from one stripe below the glass up through the glass and back to a second stripe. "
            "On the right a finger touches the glass, three of the lines end on it, and only two reach the second stripe.")
def steals(c):
    page(c, FULL, 2.7)
    y0, y1, ys = 1.75, 2.75, 1.6
    c.segment((6.7, 0.95), (6.7, 6.5), color="muted", width=0.6)
    for x, on in ((3.35, 0), (10.0, 1)):
        glass(c, x - 2.9, x + 2.9, y0, y1)
        for dx, col in ((-1.15, PLUS), (1.15, MINUS)):
            rect(c, x + dx - 0.75, ys - 0.12, x + dx + 0.75, ys + 0.12, colour=col, width=0.9, fill=tint(col, 0.6), layer=FILL)
        if on:
            finger(c, x + 0.05, y1 + 0.03, wide=1.7, tall=2.9, lean=0.25)
            words(c, x + 1.35, 4.9, ["finger"], pos="right", gap=0)
        for k in range(5):
            a, b, top = x - 0.55 - 0.3 * k, x + 0.55 + 0.3 * k, 0.9 if on and k == 1 else 0.45 + 0.78 * k
            if on and k >= 2:
                w = math.radians(284 - 23 * k)                     # the place on the skin, higher for a line from farther out
                e = (x + 0.05 + 0.88 * math.cos(w), y1 + 0.03 + 0.765 * (1 + math.sin(w)))
                c.path(soft([(a, ys + 0.12), (a, e[1] - 0.75), (a + 0.12, e[1] - 0.3), e]), color=PULL, width=1.3, arrow="->", layer=LABEL)
            else:
                n = 30
                pts = [(x - (x - a) * math.cos(math.pi * i / n), ys + 0.12 + top * math.sin(math.pi * i / n) ** 0.8) for i in range(n + 1)]
                c.path(pts, color=PULL, width=1.3, arrow="->", layer=MARK)
        words(c, x - 1.15, 1.2, "one stripe")
        words(c, x + 1.15, 1.2, "the other")
        words(c, x, 0.55, "three lines end on the skin" if on else "all lines come back")
    words(c, 0.55, y0 + 0.5, "glass", pos="right", gap=0)
    words(c, 0.55, 6.1, "no finger", pos="right", gap=0)


@figure("m3-07-sheets-of-paper", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The capacitance of a finger against the number of sheets of paper. It falls from 4.43 picofarads on the bare glass to 2.58 with one sheet, 1.82 with two, 0.97 with five and 0.54 with ten.")
def sheets(c):
    page(c, FULL, 2.5)
    at = plot(c, (1.3, 1.3, 12.6, 5.4), (-0.6, 10.6), (0, 5), range(11), range(6), "sheets of paper", "capacitance, pF", grid=True)
    pts = [at(n, through(n)) for n in range(11)]
    c.path(pts, color=PULL, width=1.0, dash="dashed")
    for n, p in enumerate(pts):
        mark(c, *p, PULL, 0.1)
        if n in (0, 1, 2, 3, 5, 10):
            words(c, p[0] + (0.2 if n < 4 else 0), p[1] + (0.24 if n < 4 else 0.36), f"{through(n):.2f}", pos="right" if n < 4 else "center", gap=0)
    says(c, 13.35, 0.25, "computed")


@figure("m3-07-pencil-foil-finger", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Five things on the glass of a screen and three rows of answers. A finger conducts, is joined to something large and is felt. The wooden end of a pencil does neither. A pen with a conducting tip in a hand does both. "
            "A finger behind thin cloth is felt more weakly. A piece of foil that nobody touches conducts, but nothing large is joined to it, and it is hardly felt.")
def five(c):
    page(c, FULL, 2.95)
    y = 3.7
    glass(c, 2.6, 13.1, y - 0.3, y)
    rows = (("does it conduct?", ("yes", "no", "yes", "yes", "yes")), ("joined to some-", ("yes", "no", "yes", "yes", "no")), ("is it felt?", ("yes", "no", "yes", "less", "hardly")))
    for k, (w, answers) in enumerate(rows):
        yy = (2.1, 1.36, 0.61)[k]
        words(c, 0.2, yy, ["joined to some-", "thing large?"] if k == 1 else w, pos="right", gap=0, line=0.36)
        for i, a in enumerate(answers):
            words(c, 3.65 + 2.1 * i, yy, a, colour=RIGHT if a == "yes" else WRONG if a == "no" else "ink", gap=0)
    for yy in (2.42, 1.79, 0.93):
        c.segment((0.2, yy), (13.1, yy), color="light", width=0.8)
    for i, w in enumerate((["finger"], ["wooden end", "of a pencil"], ["pen with a con-", "ducting tip"], ["finger behind", "thin cloth"], ["foil that", "nobody touches"])):
        x = 3.65 + 2.1 * i
        words(c, x, 2.93, w, gap=0, line=0.36)
        if i in (0, 3):
            lift = 0.14 if i == 3 else 0.02
            finger(c, x, y + lift, 0.95, 2.4, lean=0.25)
            if i == 3:
                rect(c, x - 0.95, y + 0.02, x + 0.95, y + 0.13, colour="#6D28D9", width=0.8, fill=tint("#6D28D9", 0.7), layer=MARK)
        if i == 1:
            c.path([(x - 0.17, y + 0.02), (x + 0.17, y + 0.02), (x + 0.17, y + 2.2), (x - 0.17, y + 2.2)], closed=True, color="#92400E", width=1.0, fill="#E9C48A", layer=FILL)
            c.path([(x - 0.17, y + 2.2), (x + 0.17, y + 2.2), (x, y + 2.75)], closed=True, color="#92400E", width=1.0, fill="#F6E3C5", layer=FILL)
        if i == 2:
            c.path([(x - 0.12, y + 0.45), (x + 0.12, y + 0.45), (x + 0.12, y + 2.6), (x - 0.12, y + 2.6)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.45), layer=FILL)
            finger(c, x, y + 0.02, 0.36, 0.45, fill="#111827", line_=LINE)
            for k in range(3):
                c.rounded_rect(x - 0.35, y + 1.1 + 0.33 * k, x + 0.55, y + 1.4 + 0.33 * k, 0.12, color=SKINLINE, width=0.9, fill=SKIN, layer=MARK)
        if i == 4:
            c.path([(x - 0.75, y + 0.03), (x + 0.75, y + 0.03), (x + 0.75, y + 0.12), (x - 0.75, y + 0.12)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.6), layer=FILL)
    says(c, 13.35, 0.1, "our reading, not a test")


@figure("m3-07-check-with-a-glove", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left, a finger on glass that counts as 0.10 millimetres of empty space. Right, a finger in a glove 1 millimetre thick with a permittivity of 1.6 on the same glass.")
def glove(c):
    page(c, FULL, 2.0)
    y = 1.5
    for x, on in ((3.0, 0), (8.6, 1)):
        glass(c, x - 1.9, x + 1.9, y - 0.32, y)
        if on:
            finger(c, x, y + 0.02, 1.75, 3.0, fill=tint("#6D28D9", 0.7), line_="#6D28D9")
            finger(c, x, y + 0.42, 0.95, 2.95, layer=MARK)
            words(c, x + 1.15, y + 1.55, ["glove: 1 mm,", "permittivity 1.6"], pos="right", gap=0)
        else:
            finger(c, x, y + 0.02, 0.95, 3.0)
        words(c, x, 0.75, "glass: counts as 0.10 mm", gap=0)


@figure("m3-07-lab-screen-sheets", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="An empty table for the lab. The rows are fingertip on bare glass, end of the pencil, cloth, and one to ten sheets of paper. The columns are line, broken and nothing, once with more sheets each time and once on the way back.")
def table(c):
    page(c, FULL, 3.4)
    h, x0, w = 0.47, 4.2, 1.45
    top = 7.35
    for k, t in enumerate(("line", "broken", "nothing", "line", "broken", "nothing")):
        words(c, x0 + w * (k + 0.5) + (0.2 if k > 2 else 0), top + 0.27, t, gap=0)
    words(c, x0 + 1.5 * w, top + 0.8, "one sheet more each time", gap=0)
    words(c, x0 + 4.5 * w + 0.2, top + 0.8, "on the way back", gap=0)
    names = ["fingertip, bare glass", "end of the pencil", "one layer of cloth", "1 sheet of paper", *[f"{n} sheets" for n in range(2, 11)]]
    for j, name in enumerate(names):
        y = top - h * (j + 1)
        words(c, 0.4, y + h / 2, name, pos="right", gap=0)
        for k in range(6):
            if k > 2 and j < 3:
                continue
            x = x0 + w * k + (0.2 if k > 2 else 0)
            rect(c, x, y, x + w, y + h, colour=GREY, width=0.8, fill="#ffffff", layer=FILL)
    words(c, 0.4, 0.55, "My guess: \\_\\_\\_\\_ sheets.", pos="right", gap=0)
    words(c, 5.0, 0.55, "The last good line came through \\_\\_\\_\\_ sheets.", pos="right", gap=0)
