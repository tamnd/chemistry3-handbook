"""I2, Chapter 12, Section 2: fig:exg-mark, fig:exg-strong-fast, fig:exg-two-axes, fig:exg-error-slow, fig:exg-weak-slow, fig:exg-check-map."""

import math

from _i2 import STRUT, cross, hook, page
from _i2_10 import Frame
from _i2_12 import DAY, YEAR
from _i2_12_draw import CYANIDE, FAST, SLOW, arrow, dot, flat, panel, seat, times

from chb.figlib import FULL, figure, tint

FREE = ((2.75, 1.35), (3.35, 0.55), (2.7, -0.35), (3.4, -1.05), (2.55, -1.3), (3.75, -0.2), (3.8, 1.25), (2.3, 0.45))


@figure("i2-12-mark-one-cyanide", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="Two boxes. Left, at the start: two flat ions with four empty rings each, and eight filled dots free in the water. Right, at the end: "
            "each ion has two filled dots and two empty rings, and in the water are four filled dots and four empty rings.")
def mark(c):
    page(c, FULL, 2.4)
    y = 3.35
    for k, (words, on, loose) in enumerate((("at the start", (0, 0), 8), ("at the end", (2, 2), 4))):
        x0 = 0.15 + 7.05 * k
        panel(c, x0, 1.05, x0 + 6.1, 5.55)
        c.text((x0 + 3.05, 5.82), STRUT + words, gap=0)
        for j, n in enumerate(on):
            x, yy = x0 + 1.35, y + 1.02 - 2.05 * j
            pts = flat(c, x, yy, 0.82, [CYANIDE] * 4, seats=4, turn=45, word="Ni", size=0.2)
            for i, p in enumerate(pts):
                full = (i + j) % 2 == 0 if n else False
                dot(c, p, CYANIDE, 0.17, empty=not full)
        for i, (u, v) in enumerate(FREE):
            full = i < loose if loose == 8 else i % 2 == 0
            dot(c, (x0 + 1.35 + 0.98 * u, y + v), CYANIDE, 0.17, empty=not full)
    c.arrow((6.4, y), (7.05, y), color="ink", width=1.7)
    dot(c, (1.0, 0.55), CYANIDE, 0.17)
    c.text((1.35, 0.55), STRUT + "cyanide with a mark", pos="right", gap=0)
    dot(c, (6.0, 0.55), CYANIDE, 0.17, empty=True)
    c.text((6.35, 0.55), STRUT + "cyanide without one: the same for chemistry", pos="right", gap=0)



@figure("i2-12-strong-and-fast", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three bars for the logarithm of beta: nickel with four cyanide 30.2, iron(II) with six 35.4, iron(III) with six 43.6. Beside nickel: "
            "exchange over before the first look. Beside both iron complexes: no exchange found.")
def strong_and_fast(c):
    page(c, FULL, 2.2)
    f = Frame(c, 3.0, 1.0, 8.7, 4.95, (0, 45), (0, 3))
    f.axes((0, 10, 20, 30, 40), (), r"$\log\beta$", "", grid="both")
    c.text((9.1, 5.25), STRUT + r"\textbf{exchange}", pos="right", gap=0)
    c.text((f.left, 5.25), STRUT + r"\textbf{strength}", pos="right", gap=0)
    for k, (word, v, says, hue) in enumerate(((r"\mathrm{[Ni(CN)_4]^{2-}}", 30.2, "over before the first look", FAST),
                                             (r"\mathrm{[Fe(CN)_6]^{4-}}", 35.4, "none found", SLOW), (r"\mathrm{[Fe(CN)_6]^{3-}}", 43.6, "none found", SLOW))):
        y = f.y(2.5 - k)
        c.rounded_rect(f.left, y - 0.36, f.x(v), y + 0.36, 0.02, fill=tint(CYANIDE, 0.6), color=CYANIDE, width=1.0)
        c.label((f.left - 0.15, y), word, pos="left", gap=0)
        c.label((f.x(v) - 0.12, y), f"{v:.1f}", pos="left", gap=0)
        c.text((9.1, y), STRUT + says, pos="right", gap=0, color=hue)


MAP = ((r"\mathrm{[Ni(CN)_4]^{2-}}", 30.2, 1.0, "down", (0, -0.42)), (r"\mathrm{[Cu(NH_3)_4]^{2+}}", 12.4, 1.0, "down", (0, -0.42)),
       (r"\mathrm{[FeCl]^{2+}}", 1.48, 1.0, "down", (0.75, -0.02)), (r"\mathrm{[Fe(CN)_6]^{3-}}", 43.6, 3 * DAY, "up", (-1.35, 0)),
       (r"\mathrm{[Co(edta)]^{2-}}", 18.2, 780.0, "", (0, 0.42)), (r"\mathrm{[CrCl_2(H_2O)_4]^{+}}", -0.91, 6 * 3600.0, "up", (1.75, 0.1)))


@figure("i2-12-two-words-two-axes", size=(FULL, 3.25), aspect="auto", kind="graph",
        alt="A map. To the right the logarithm of the constant from minus 5 to 50, upwards the time of the exchange from fast to slow. Low and right: "
            "nickel with four cyanide. Low and left: iron(III) with chloride and copper with ammonia. High and left: chromium(III) with two "
            "chlorides. High and right: iron(III) with six cyanide. In the middle, 13 minutes: cobalt(II) with EDTA.")
def two_axes(c):
    page(c, FULL, 3.25)
    f = Frame(c, 2.35, 1.3, 13.0, 7.3, (-6, 50), (-1.2, 6.4))
    c.rounded_rect(f.left, f.low, f.right, f.high, 0.01, fill="#F8FAFC", color="#94A3B8", width=0.8)
    my = f.y(2.6)
    c.segment((f.x(10), f.low), (f.x(10), f.high), color="#94A3B8", width=0.8, dash="dashed")
    c.segment((f.left, my), (f.right, my), color="#94A3B8", width=0.8, dash="dashed")
    for v in (0, 10, 20, 30, 40, 50):
        c.segment((f.x(v), f.low), (f.x(v), f.low - 0.1), color="ink", width=0.9)
        c.label((f.x(v), f.low - 0.14), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    for t, word in ((1, "1 s"), (60, "1 minute"), (3600, "1 hour"), (DAY, "1 day"), (10 * DAY, "10 days")):
        c.segment((f.left, f.y(math.log10(t))), (f.left - 0.1, f.y(math.log10(t))), color="ink", width=0.9)
        c.text((f.left - 0.16, f.y(math.log10(t))), STRUT + word, pos="left", gap=0)
    for word, v, t, way, (u, w) in MAP:
        p = f.at(v, math.log10(t))
        colour = FAST if way == "down" else SLOW if way == "up" else "#475569"
        c.circle(p, 0.14, fill=colour, color=colour)
        if way:
            s = -1 if way == "down" else 1
            c.arrow((p[0], p[1] + 0.14 * s), (p[0], p[1] + 0.72 * s), color=colour, width=1.5)
        q = (p[0] + (0.2 if (way == "down" and u == 0) else 0) + u, p[1] + (0.42 if way == "down" and u == 0 else w))
        c.label(q, word, pos="center", gap=0, color=colour, halo=True)
    for x, y, words, side in ((f.left + 0.15, my + 0.25, "weak and slow", "right"), (f.right - 0.15, my + 0.25, "strong and slow", "left"),
                              (f.left + 0.15, my - 0.27, "weak and fast", "right"), (f.right - 0.15, my - 0.27, "strong and fast", "left")):
        c.text((x, y), STRUT + rf"\textit{{{words}}}", pos=side, gap=0, color="mutedtext")
    c.text((f.right, 0.5), STRUT + r"$\log$ of the constant: stronger to the right", pos="left", gap=0)
    c.text((0.15, 7.75), STRUT + "time of the exchange", pos="right", gap=0)


def valleys(x0, x1, top, deep):
    """A curve with two valleys of the same depth and a pass between them."""
    pts = []
    for k in range(121):
        s = k / 120
        w = math.sin(2 * math.pi * s) ** 2 if 0.25 <= s <= 0.75 else 1.0
        base = -deep * (math.exp(-((s - 0.25) / 0.09) ** 2) + math.exp(-((s - 0.75) / 0.09) ** 2))
        bump = top * math.exp(-((s - 0.5) / 0.085) ** 2)
        pts.append((x0 + (x1 - x0) * s, base + bump, w))
    return [(x, y) for x, y, _ in pts]


@figure("i2-12-error-stable-is-slow", size=(FULL, 2.55), aspect="auto", kind="energy-profile",
        alt="Left, crossed out: one axis with weak and fast at one end and strong and slow at the other. Right, with a hook: two curves with two "
            "valleys of the same depth. In the upper one the pass between them is low and the exchange fast, in the lower one the pass is high "
            "and the exchange slow.")
def error(c):
    page(c, FULL, 2.55)
    panel(c, 0.15, 0.2, 5.0, 6.25)
    c.arrow((0.75, 3.2), (4.55, 3.2), color="ink", width=1.6)
    for x, a, b, side in ((0.75, "weak", "fast", "right"), (4.4, "strong", "slow", "left")):
        c.text((x, 3.75), STRUT + a, pos=side, gap=0)
        c.text((x, 2.65), STRUT + b, pos=side, gap=0)
    cross(c, 4.55, 5.8, 0.18)
    c.text((0.45, 5.8), STRUT + "one axis for both", pos="right", gap=0)
    panel(c, 5.3, 0.2, 13.3, 6.25)
    hook(c, 12.85, 5.8, 0.2)
    c.text((5.6, 5.8), STRUT + "the same depth, two passes", pos="right", gap=0)
    for y, top, words, hue in ((4.55, 0.05, "low pass: fast", FAST), (1.55, 1.05, "high pass: slow", SLOW)):
        pts = [(x, y + v) for x, v in valleys(5.7, 10.4, top, 0.95)]
        c.path(pts, color=hue, width=2.0)
        low = min(p[1] for p in pts)
        c.segment((6.1, low), (10.0, low), color="#94A3B8", width=0.8, dash="dotted")
        c.text((10.55, y), STRUT + words, pos="right", gap=0, color=hue)
        c.circle((pts[30][0], low + 0.14), 0.13, fill=hue, color=hue)


SLOWEST = ((r"\mathrm{[CoBr_2(NH_3)_4]^{+}}", 300.0, "bromide"), (r"\mathrm{[Co(NH_3)_5(H_2O)]^{3+}}", 24.5 * 3600, "water"),
           (r"\mathrm{[Cr(H_2O)_6]^{3+}}", 40 * 3600.0, "water"), (r"\mathrm{[Cr(NCS)(NH_3)_5]^{2+}}", 74 * DAY, "thiocyanate"),
           (r"\mathrm{[Co(NCS)(NH_3)_5]^{2+}}", 6.9 * YEAR, "thiocyanate"))


@figure("i2-12-weak-and-slow", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Five points on a scale of half-lives in powers of ten. The green bromide about 5 minutes, cobalt with ammonia and water 24.5 hours, "
            "chromium with water about 40 hours, chromium with thiocyanate 74 days, cobalt with thiocyanate 6.9 years.")
def weak_and_slow(c):
    page(c, FULL, 2.65)
    x0, x1, y0, top = 4.0, 12.9, 1.0, 6.3
    lo, hi = 0.0, 9.6
    at = lambda t: x0 + (math.log10(t) - lo) / (hi - lo) * (x1 - x0)
    c.segment((x0, y0), (x1, y0), color="ink", width=1.1)
    for t, word in ((1, "1 s"), (60, "1 min"), (3600, "1 hour"), (DAY, "1 day"), (YEAR, "1 year"), (100 * YEAR, "100 years")):
        c.segment((at(t), y0), (at(t), top), color="light", width=0.6)
        c.segment((at(t), y0), (at(t), y0 - 0.1), color="ink", width=0.9)
        c.text((at(t), y0 - 0.42), STRUT + word, gap=0)
    for k, (word, t, goes) in enumerate(SLOWEST):
        y = 5.8 - 1.02 * k
        hue = "#1D4ED8" if "Co" in word else "#7C3AED"
        c.label((x0 - 0.2, y), word, pos="left", gap=0, color=hue)
        c.segment((x0, y), (at(t), y), color=hue, width=1.0, dash="dotted")
        c.circle((at(t), y), 0.14, fill=hue, color=hue)
        c.text((at(t) - 0.25, y + 0.3), STRUT + goes + " goes", pos="left", gap=0, color="mutedtext", halo=True)


@figure("i2-12-check-where-on-the-map", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A map with two axes, stronger to the right and slower upwards. A stands high and left, B low and right, C high and right, D low and left.")
def check_map(c):
    page(c, FULL, 2.4)
    x0, y0, x1, y1 = 3.6, 0.75, 9.9, 5.8
    panel(c, x0, y0, x1, y1)
    c.segment(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), color="#94A3B8", width=0.8, dash="dashed")
    c.segment((x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2), color="#94A3B8", width=0.8, dash="dashed")
    for word, u, v in (("A", 0.18, 0.8), ("B", 0.84, 0.16), ("C", 0.74, 0.72), ("D", 0.3, 0.25)):
        p = (x0 + u * (x1 - x0), y0 + v * (y1 - y0))
        c.circle(p, 0.15, fill="#1D4ED8", color="#1D4ED8")
        c.text((p[0] + 0.42, p[1]), STRUT + rf"\textbf{{{word}}}", gap=0)
    c.arrow((x0, 0.45), (x1, 0.45), color="ink", width=1.2)
    c.text((x1 + 0.15, 0.45), STRUT + "stronger", pos="right", gap=0)
    c.arrow((x0 - 0.3, y0), (x0 - 0.3, y1), color="ink", width=1.2)
    c.text((x0 - 0.5, y1 - 0.15), STRUT + "slower", pos="left", gap=0)
