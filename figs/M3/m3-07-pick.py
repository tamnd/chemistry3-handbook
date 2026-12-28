"""M3, Chapter 7, Section 6, the wrong idea, a problem and the summary: limits of two classes, a field that breaks a layer, and three words on one page."""

from _loop import branch
from _m3_07 import *


@figure("m3-07-much-or-steady", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The change of the capacitance that three classes allow, against temperature. C0G is a thin line at zero from minus 55 to 125 degrees. X7R is a band of plus and minus 15 percent over the same temperatures. "
            "Y5V may go from plus 22 to minus 82 percent between minus 30 and 85 degrees.")
def steady(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.6, 1.35, 12.6, 5.95), (-65, 135), (-90, 30), (-55, -30, 0, 25, 85, 125), (-80, -60, -40, -20, 0, 20), "temperature, °C", r"allowed change in percent",
              tick=lambda v: str(v).replace("-", "−"), ytick=lambda v: str(v).replace("-", "−"), grid=True)
    for lo, hi, a, b, col, sh in ((-82, 22, -30, 85, CRACK, 0.85), (-15, 15, -55, 125, PULL, 0.72), (-0.54, 0.54, -55, 125, "#111827", 0.0)):
        p, q = at(a, lo), at(b, hi)
        rect(c, *p, *q, colour=col, width=1.2 if sh else 0.4, fill=tint(col, sh), layer=FILL)
    x, y = at(27, -48)
    words(c, x, y, ["Y5V: from +22 to −82", "between −30 and 85 °C"], gap=0)
    x, y = at(105, 0)
    words(c, x, at(0, 9)[1], "X7R: ±15", gap=0)
    words(c, x, at(0, -8)[1], "C0G: ±0.54", gap=0)
    says(c, 13.35, 0.28, "our drawing of the limits")


@figure("m3-07-field-that-breaks", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="A thin layer between two plates, three times. First a few electrons come free at a fault in the layer. Then each of them frees others, one becomes two and two become four. At last a dark path goes through the whole layer.")
def breaks(c):
    page(c, FULL, 2.35)
    for i, w in enumerate((["the first electrons come", "free at a fault"], ["each one frees others"], ["a path burns through"])):
        x = 2.35 + 4.35 * i
        x0, x1, y0, y1 = x - 1.95, x + 1.95, 1.75, 4.85
        slab(c, x0, y0, x1, y1, SOLID, 0.86)
        plate(c, x0, x1, y1 + 0.12, 0.24)
        plate(c, x0, x1, y0 - 0.12, 0.24)
        words(c, x0 + 0.2, y1 + 0.5, "+", gap=0)
        words(c, x0 + 0.2, y0 - 0.45, "−", gap=0)
        fault = soft([(x - 0.3, 2.35), (x + 0.05, 2.2), (x + 0.35, 2.4), (x + 0.2, 2.65), (x - 0.15, 2.7)], closed=True)
        c.path(fault, closed=True, color=LINE, width=1.0, fill="#ffffff", layer=MAIN)
        words(c, x, 0.55, w, gap=0)
        if i == 0:
            for dx, dy in ((-0.05, 0.0), (0.28, 0.42)):
                charge(c, x + dx, 2.5 + dy, -1, 0.13)
            words(c, x + 0.7, 2.45, "fault", pos="right", gap=0)
        if i == 1:
            lev = [[(0, 2.45)], [(-0.45, 3.1), (0.45, 3.1)], [(-0.95, 3.85), (-0.3, 3.95), (0.3, 3.95), (0.95, 3.85)]]
            for a, b in zip(lev, lev[1:], strict=False):
                for k, p in enumerate(b):
                    q = a[k // 2]
                    c.path([(x + q[0] + 0.16 * (p[0] - q[0]), q[1] + 0.2), (x + p[0] - 0.16 * (p[0] - q[0]), p[1] - 0.2)], arrow="->", color=LINE, width=1.0)
            for row in lev:
                for dx, yy in row:
                    charge(c, x + dx, yy, -1, 0.13)
        if i == 2:
            pts = [(x, 1.75), (x + 0.08, 2.4), (x - 0.12, 2.9), (x + 0.14, 3.4), (x - 0.05, 3.9), (x + 0.1, 4.4), (x + 0.02, 4.85)]
            c.path(pts, color="#111827", width=5.0, layer=MARK)
            for a, b in (((x - 0.12, 2.9), (x - 0.6, 3.35)), ((x + 0.14, 3.4), (x + 0.65, 3.75)), ((x - 0.05, 3.9), (x - 0.5, 4.3))):
                c.segment(a, b, color="#111827", width=2.2, layer=MARK)


@figure("m3-07-error-insulators-do-nothing", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Two pairs of plates with polyethylene between them. Left, crossed out: the charges in the solid stand still, and each plate holds four charges as in air. Right, with a hook: the charges in the solid lean, and each plate holds nine.")
def nothing(c):
    page(c, FULL, 2.45)
    c.segment((6.7, 0.4), (6.7, 5.9), color="muted", width=0.6)
    yt, yb = 4.75, 1.75
    for x0, x1, n in ((0.9, 5.7, 4), (7.6, 12.6, 9)):
        good = n == 9
        for y, sg in ((yt, 1), (yb, -1)):
            rect(c, x0, y - 0.25, x1, y + 0.25, colour=LINE, width=0.9, fill=tint(METAL, 0.6), layer=FILL)
            for k in range(n):
                charge(c, x0 + (x1 - x0) * (k + 0.5) / n, y, sg, 0.17)
        slab(c, x0, yb + 0.33, x1, yt - 0.33, POLYMER, 0.86)
        for k in range(5):
            for y in (2.6, 3.25, 3.9):
                x = x0 + (x1 - x0) * (k + 0.5) / 5
                if good:
                    charge(c, x, y + 0.13, -1, 0.12)
                    charge(c, x, y - 0.13, 1, 0.12)
                else:
                    c.circle((x, y), 0.22, fill=tint(MINUS, 0.8), color=MINUS, width=0.8, layer=MAIN)
                    charge(c, x, y, 1, 0.1)
        x = (x0 + x1) / 2
        (hook if good else cross)(c, x - 1.95, 5.6, 0.2)
        words(c, x - 1.55, 5.6, "charges that lean" if good else "charges that stand still", pos="right", gap=0)
        words(c, x, 1.0, "2.25 times as much on the plates" if good else "as much as in air", gap=0)


@figure("m3-07-problem-lighter-and-scale", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Two graphs of the push against time. In the lighter a sharp push lasts a hundredth of a second. On the scale the bowl presses with the same weight from the start to the end of a minute.")
def two_jobs(c):
    page(c, FULL, 2.55)
    for x0, title, xs, ticks, lab in ((0.8, "lighter for a stove", (0, 0.04), (0, 0.01, 0.02, 0.03, 0.04), "time, s"), (7.5, "kitchen scale", (0, 80), (0, 20, 40, 60, 80), "time, s")):
        at = plot(c, (x0, 1.35, x0 + 5.2, 4.7), xs, (0, 1.2), ticks, (), lab, "push")
        words(c, x0 + 3.2, 5.95, title)
        if xs[1] < 1:
            pts = [(0, 0), (0.01, 0), *[(0.01 + 0.01 * k / 20, math.sin(math.pi * k / 20)) for k in range(21)], (0.04, 0)]
        else:
            pts = [(0, 0), (8, 0), (8.6, 0.8), (68, 0.8), (68.6, 0), (80, 0)]
        line(c, at, pts, SOLID, 2.2)
        a, b, y = (0.01, 0.02, 1.08) if xs[1] < 1 else (8, 68, 0.92)
        words(c, at((a + b) / 2, 0)[0], at(0, y)[1] + 0.05, "a hundredth of a second" if xs[1] < 1 else "a minute", gap=0) if xs[1] > 1 else words(c, at(0.0205, 0)[0], at(0, 0.8)[1], ["a hundredth", "of a second"], pos="right", gap=0)
    says(c, 13.35, 0.2, "invented")


@figure("m3-07-summary-field", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three cards. Lean: a solid between two plates, its charges shifted. Press: a block under a push with plus and minus on its faces. Choose: a loop of polarization against field.")
def summary(c):
    page(c, FULL, 2.6)
    for i, (t, a, b) in enumerate((("lean", "every solid", r"$C = \varepsilon_0\varepsilon_\mathrm{r}A/d$"), ("press", "a crystal without a centre", r"$\varepsilon = d_{33}\,\mathcal{E}$"),
                                   ("choose", "an ion beside the middle", "a rest at zero field"))):
        x = 2.3 + 4.4 * i
        panel(c, x - 2.1, 0.2, x + 2.1, 6.4, t)
        words(c, x, 1.25, a, gap=0)
        words(c, x, 0.65, b, gap=0)
        if i == 0:
            plate(c, x - 1.6, x + 1.6, 5.3, 0.22)
            plate(c, x - 1.6, x + 1.6, 2.2, 0.22)
            slab(c, x - 1.6, 2.4, x + 1.6, 5.1, SOLID, 0.86)
            for k in range(4):
                for y in (3.0, 3.75, 4.5):
                    charge(c, x - 1.2 + 0.8 * k, y + 0.15, -1, 0.14)
                    charge(c, x - 1.2 + 0.8 * k, y - 0.15, 1, 0.14)
        if i == 1:
            slab(c, x - 0.95, 2.95, x + 0.95, 4.55, SOLID, 0.86)
            for k in range(4):
                charge(c, x - 0.69 + 0.46 * k, 4.75, 1, 0.14)
                charge(c, x - 0.69 + 0.46 * k, 2.75, -1, 0.14)
            arrow(c, x, 5.75, x, 5.05, CRACK, 3.0)
            arrow(c, x, 1.75, x, 2.45, CRACK, 3.0)
        if i == 2:
            cy = 3.75
            c.path([(x - 1.75, cy), (x + 1.8, cy)], arrow="->", width=1.0, color=LINE)
            c.path([(x, 2.1), (x, 5.6)], arrow="->", width=1.0, color=LINE)
            for sd in (1, -1):
                c.path([(x + 0.55 * u, cy + 1.35 * branch(u, sd)) for u in [-3 + 6 * k / 150 for k in range(151)]], color=SOLID, width=2.0)
            for sd in (1, -1):
                dot(c, x, cy + 1.35 * branch(0, sd), LINE, 0.1)
