"""F5, Chapter 6, Section 1: strips under a bell, the lines that add them, and what the limits hold."""

from _f5_06 import (BAD, CHOSEN, FILL, FINE, FULL, INK, LOST, PAPER, PITCH, RAW, ROOT2PI, STRUT, Plot, area, bell, card, cross, figure, inside, letter, line, lines,
                    math, np, number, page, pct, row, strips, tick, tint)


@figure("f5-06-strips", size=(FULL, 2.5), kind="graph",
        alt="A bell from 0 to 12 seconds with its top of 100 millivolts at 6 seconds. Thirteen readings, one every second, and twelve strips with slanted tops between them. Their areas are 2.8, 9.0, 23.0, 46.6, "
            "74.5 and 94.1 and then the same numbers backwards.")
def twelve(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.2, 1.15, 13.2, 5.75), (0, 12), (0, 112))
    x = np.arange(13)
    y = bell(100, 6, 2)(x)
    total = 0
    for k in range(12):
        a = strips(x[k:k + 2], y[k:k + 2])
        total += a
        p.fill(line(k, y[k], k + 1, y[k + 1]), None, k, k + 1, CHOSEN, 0.85 if k % 2 else 0.7, n=2)
        high = min(y[k], y[k + 1])
        p.text(k + 0.5, high / 2 if high > 20 else max(y[k], y[k + 1]) + 7, f"{a:.1f}", size=FINE)
    assert abs(total - 499.7) < 0.05, total
    for k in range(13):
        p.upright(k, 0, y[k], color=INK, width=0.7)
    p.points(x, y, width=1.3)
    p.dots(x, y, r=2.0)
    p.axes(range(0, 13, 2), (0, 50, 100), "time in s", "signal in mV")


@figure("f5-06-strip-code", size=(FULL, 2.5), kind="drawing",
        alt="Left, three lines of the program: left is the reading at the left side minus the floor, right the same at the right side, and the sum grows by the width times half of left plus right. Under them the numbers of "
            "the third strip: 61 minus 0, 100 minus 0, and 2 times 161 over 2 is 161. Right, the strip itself from 4 to 6 seconds.")
def strip_code(c):
    page(c, FULL, 2.5)
    w = 8.25
    c.polygon([(0.05, 0.25), (0.05 + w, 0.25), (0.05 + w, 6.1), (0.05, 6.1)], fill=PAPER, color="muted", width=0.7, layer=FILL)
    prog = (("left := y[i-1] - floor(x[i-1])", r"61 $-$ 0 = 61", "the left side of the strip"),
            ("right := y[i] - floor(x[i])", r"100 $-$ 0 = 100", "the right side"),
            ("sum = sum + (x[i]-x[i-1])*(left+right)/2", r"2 $\times$ (61 + 100)/2 = 161", "the width times the mean"))
    for k, (words, numbers, what) in enumerate(prog):
        assert len(words) * PITCH + 0.36 < w
        y = 5.6 - 1.9 * k
        row(c, 0.25, y, words)
        c.text((0.62, y - 0.58), STRUT + numbers, color=CHOSEN, pos="right", gap=0)
        c.text((0.62, y - 1.06), STRUT + what, color=RAW, pos="right", gap=0)
    p = Plot(c, (9.7, 1.15, 13.0, 5.6), (3.2, 6.8), (0, 112))
    p.fill(line(4, 61, 6, 100), None, 4, 6, CHOSEN, 0.75, n=2)
    p.curve(bell(100, 6, 2), color=RAW, width=0.8, dash="dashed")
    p.points((4, 6), (61, 100), width=1.4)
    p.upright(4, 0, 61, width=2.2)
    p.upright(6, 0, 100, width=2.2)
    p.dots((4, 6), (61, 100), r=2.2)
    p.axes((4, 6), (0, 61, 100), "time in s", "signal in mV")
    p.text(5, 32, "161")


@figure("f5-06-share-inside", size=(FULL, 1.95), kind="graph",
        alt="Four bells with limits on both sides of the top. At 1 sigma 68.3 percent lie inside and 31.7 outside. At 2 sigma 95.4 inside and 4.6 outside. At 2.5 sigma 98.8 inside and 1.2 outside. At 3 sigma "
            "99.7 inside and 0.3 outside.")
def shares(c):
    page(c, FULL, 1.95)
    f = bell()
    for k, a in enumerate((1, 2, 2.5, 3)):
        x = 0.15 + 3.35 * k
        p = Plot(c, (x, 1.75, x + 3.0, 4.75), (-3.8, 3.8), (0, 1.08))
        p.fill(f, None, -a, a, CHOSEN, 0.75)
        p.fill(f, None, -3.8, -a, LOST, 0.5)
        p.fill(f, None, a, 3.8, LOST, 0.5)
        p.curve(f)
        for s in (-1, 1):
            p.upright(s * a, 0, 0.72 if a > 1 else 0.86, width=1.4)
        p.axes(left=False)
        for s, words in ((-1, rf"$-{a}\,\sigma$"), (1, rf"$+{a}\,\sigma$")):
            c.text((p.at(s * a, 0)[0], 1.43), STRUT + words, size=FINE, color=CHOSEN)
        c.text((x + 1.5, 0.8), STRUT + "inside " + pct(inside(-a, a)), color=CHOSEN)
        c.text((x + 1.5, 0.32), STRUT + "outside " + pct(100 - inside(-a, a)), color=LOST)


@figure("f5-06-move-the-limits", size=(FULL, 2.3), kind="graph",
        alt="A bell with a left limit 1.5 sigma before the top and a right limit 2.5 sigma behind it. Between them lie 92.7 percent of the area, before them 6.7 percent and behind them 0.6 percent.")
def limits(c):
    page(c, FULL, 2.3)
    f, a, b = bell(), -1.5, 2.5
    assert abs(inside(a, b) - 92.7) < 0.05
    p = Plot(c, (0.8, 1.15, 12.8, 5.4), (-4, 4), (0, 1.1))
    p.fill(f, None, a, b, CHOSEN, 0.75)
    p.fill(f, None, -4, a, LOST, 0.5)
    p.fill(f, None, b, 4, LOST, 0.5)
    p.curve(f)
    for v, words, pos in ((a, "first limit", "left"), (b, "second limit", "right")):
        p.upright(v, 0, 0.85, width=1.6)
        p.text(v + (-0.08 if pos == "left" else 0.08), 0.8, words, CHOSEN, pos)
    p.axes((-4, -3, -2, -1, 0, 1, 2, 3, 4), (), r"distance from the top, in $\sigma$", "", left=False)
    p.text(0.1, 0.4, pct(inside(a, b)), size="large")
    p.text(-2.75, 0.3, pct(inside(-20, a)), LOST)
    p.text(3.2, 0.3, pct(inside(b, 20)), LOST)


def box(c, x0, x1, y, words, color="muted", fill="white"):
    card(c, x0, y - 0.62, x1, y + 0.62, color=color, fill=fill, width=1.1)
    for k, w in enumerate(words):
        c.text(((x0 + x1) / 2, y + 0.23 * (len(words) - 1) - 0.46 * k), STRUT + w, color=color if color != "muted" else INK)


@figure("f5-06-error-area-is-given", size=(FULL, 1.85), kind="drawing",
        alt="Above, crossed out: from the instrument an arrow goes straight to the area. Below, with a tick: from the readings the way goes through two blue boxes, you choose the limits and you choose the floor, then to adding, "
            "and only then to the area.")
def given(c):
    page(c, FULL, 1.85)
    y = 3.65
    box(c, 1.2, 4.0, y, ("the instrument",))
    box(c, 10.6, 13.3, y, ("the area",))
    c.arrow((4.1, y), (10.5, y), color=BAD, width=1.4)
    cross(c, 7.3, y, 0.28)
    c.text((7.3, y + 0.62), STRUT + "measured it", color=BAD)
    cross(c, 0.5, y)
    y = 1.35
    tick(c, 0.5, y)
    parts = ((1.2, 3.1, ("the", "readings"), "muted"), (3.75, 6.05, ("you choose", "the limits"), CHOSEN), (6.7, 9.0, ("you choose", "the floor"), CHOSEN),
             (9.65, 11.15, ("adding",), "muted"), (11.8, 13.3, ("the area",), "muted"))
    for k, (x0, x1, words, col) in enumerate(parts):
        box(c, x0, x1, y, words, col, tint(CHOSEN, 0.9) if col == CHOSEN else "white")
        if k:
            c.arrow((parts[k - 1][1] + 0.08, y), (x0 - 0.08, y), color=INK, width=1.3)
    lines(c, 3.75, 0.38, ("write both of them beside the number",), color=CHOSEN)


@figure("f5-06-check-limits", size=(FULL, 1.8), kind="graph",
        alt="Three bells. A has limits 2 sigma before and 2 sigma behind the top. B has limits 3 sigma before and 2 sigma behind it. C has limits 3 sigma before and 3 sigma behind it.")
def check(c):
    page(c, FULL, 1.8)
    f = bell()
    assert [round(100 - inside(a, b), 1) for a, b in ((-2, 2), (-3, 2), (-3, 3))] == [4.6, 2.4, 0.3]
    for k, (a, b) in enumerate(((-2, 2), (-3, 2), (-3, 3))):
        x = 0.3 + 4.45 * k
        p = Plot(c, (x, 1.1, x + 3.95, 4.2), (-3.9, 3.9), (0, 1.08))
        p.fill(f, None, a, b, CHOSEN, 0.8)
        p.curve(f)
        for v in (a, b):
            p.upright(v, 0, 0.7, width=1.5)
        p.axes((-3, -2, -1, 0, 1, 2, 3), (), r"in $\sigma$ from the top", left=False)
        letter(c, x + 0.35, 4.0, "ABC"[k])
