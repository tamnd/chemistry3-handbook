"""I2, Chapter 12, Section 4: fig:exg-push, fig:exg-table-inert, fig:exg-check-labile, fig:exg-loss, fig:exg-nickel, fig:exg-chromium,
fig:exg-trick."""

import math

from _i2 import STRUT, page, shelves
from _i2_10 import Frame
from _i2_12 import WATER, barrier, loss
from _i2_12_draw import EDGE, FAST, NEW, OLD, SLOW, dot, flat, panel

from chb.figlib import FULL, figure, tint

UPPER, LOWER = "#7C3AED", "#0F6868"
SLOW_ONES = {(3, "high"), (4, "low"), (5, "low"), (6, "low")}


def lobes(c, x, y, size, turn, colour, filled=True):
    """Four leaves of a d orbital in the plane of the page."""
    for k in range(4):
        a = math.radians(turn + 90 * k)
        pts = []
        for n in range(41):
            t = -math.pi / 4 + math.pi / 2 * n / 40
            r = size * math.cos(2 * t)
            pts.append((x + r * math.cos(a + t), y + r * math.sin(a + t)))
        c.path(pts, color=colour, width=1.2, fill=tint(colour, 0.65) if filled else None, closed=True, dash="solid" if filled else "dashed")


def pair(c, x, y, way):
    """A ligand with its pair on the side of the metal."""
    c.circle((x, y), 0.3, fill=tint(OLD, 0.7), color=OLD, width=1.1)
    for s in (-0.11, 0.11):
        c.circle((x + 0.45 * way[0] + s * way[1], y + 0.45 * way[1] + s * way[0]), 0.055, fill=OLD, color=OLD)


@figure("i2-12-electrons-that-push", size=(FULL, 2.55), aspect="auto", kind="orbital",
        alt="Left: a metal between four ligands, with an electron in an orbital that points at them. The bond to the right one is longer, with an arrow "
            "outwards. Right: an orbital that points between the ligands. A newcomer comes in from the corner between two of them.")
def push(c):
    page(c, FULL, 2.55)
    for x, turn, colour, title in ((3.5, 0, UPPER, "points at the ligands"), (10.0, 45, LOWER, "points between them")):
        y = 3.3
        lobes(c, x, y, 1.15, turn, colour)
        c.circle((x, y), 0.17, fill="#CBD5E1", color=EDGE, width=1.0)
        far = 2.2 if turn == 0 else 1.75
        for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            d = far if (u, v) == (1, 0) else 1.75
            pair(c, x + d * u, y + d * v, (-u, -v))
        c.text((x, 0.45), STRUT + title, gap=0, color=colour)
    c.arrow((6.05, 3.3), (6.65, 3.3), color=SLOW, width=1.6)
    c.text((5.45, 4.2), STRUT + "an electron here", pos="right", gap=0, color="mutedtext")
    c.text((5.45, 3.8), STRUT + "loosens the bond", pos="right", gap=0, color="mutedtext")
    c.circle((12.1, 5.4), 0.3, fill=tint(NEW, 0.7), color=NEW, width=1.1)
    c.arrow((11.83, 5.13), (11.15, 4.45), color=NEW, width=1.6)
    c.text((12.0, 4.7), STRUT + "newcomer", pos="right", gap=0, color=NEW)


@figure("i2-12-table-of-inert", size=(FULL, 2.85), aspect="auto", kind="structure",
        alt="Two rows of small shelves. The upper row has high spin for d0 to d10, the lower row low spin for d4 to d7. Four are marked slow: d3, and "
            "with low spin d4, d5 and d6. The others are fast.")
def table(c):
    page(c, FULL, 2.85)
    x = lambda n: 0.75 + 1.196 * n
    for n in range(11):
        c.label((x(n), 6.9), f"d^{{{n}}}", pos="center", gap=0)
    for spin, y, counts in (("high", 4.35, range(11)), ("low", 1.1, (4, 5, 6, 7))):
        for n in counts:
            slow = (n, spin) in SLOW_ONES
            c.rounded_rect(x(n) - 0.57, y - 0.75, x(n) + 0.57, y + 2.1, 0.08, fill=tint(SLOW, 0.86) if slow else "white", color=SLOW if slow else "#CBD5E1",
                           width=1.6 if slow else 0.8)
            shelves(c, x(n), y, 1.15, n, spin, names=False, w=0.24, side=0.42)
            c.text((x(n), y - 0.48), STRUT + ("slow" if slow else "fast"), gap=0, color=SLOW if slow else FAST)
    c.text((0.2, 2.3), STRUT + "above: high spin", pos="right", gap=0, color="mutedtext")
    c.text((0.2, 1.75), STRUT + "right: low spin", pos="right", gap=0, color="mutedtext")


CARDS = ((r"\mathrm{[V(H_2O)_6]^{2+}}", ""), (r"\mathrm{[V(H_2O)_6]^{3+}}", ""), (r"\mathrm{[Fe(H_2O)_6]^{2+}}", "high spin"),
         (r"\mathrm{[Co(NH_3)_6]^{3+}}", "low spin"), (r"\mathrm{[Cu(H_2O)_6]^{2+}}", ""))


@figure("i2-12-check-labile-or-inert", size=(FULL, 1.15), aspect="auto", kind="structure",
        alt="Five cards: 1 vanadium(II) with six water, 2 vanadium(III) with six water, 3 iron(II) with six water and high spin, 4 cobalt(III) with six "
            "ammonia and low spin, 5 copper(II) with six water.")
def check(c):
    page(c, FULL, 1.15)
    for k, (word, spin) in enumerate(CARDS):
        x0 = 0.12 + 2.66 * k
        panel(c, x0, 0.25, x0 + 2.55, 2.65)
        c.text((x0 + 1.27, 2.2), STRUT + rf"\textbf{{{k + 1}}}", gap=0)
        c.label((x0 + 1.27, 1.45), word, pos="center", gap=0)
        if spin:
            c.text((x0 + 1.27, 0.7), STRUT + spin, gap=0, color="mutedtext")


@figure("i2-12-loss-on-the-way", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Bars for d0 to d10 in tenths of the gap. With high spin: 0, minus 0.57, minus 1.14, plus 2, minus 3.14, 0, minus 0.57, minus 1.14, plus 2, "
            "minus 3.14, 0. With low spin: d4 plus 1.43, d5 plus 0.86, d6 plus 4, d7 minus 1.14.")
def losses(c):
    page(c, FULL, 2.9)
    f = Frame(c, 1.3, 0.75, 13.1, 6.55, (-0.6, 10.6), (-4, 5))
    for v in (-4, -2, 0, 2, 4):
        c.segment((f.left, f.y(v)), (f.right, f.y(v)), color="ink" if v == 0 else "light", width=1.1 if v == 0 else 0.6)
        c.label((f.left - 0.14, f.y(v)), f"{v:+d}" if v else "0", pos="left", gap=1, size="footnotesize", tick=True)
    for n in range(11):
        both = 4 <= n <= 7
        for spin, off in ((False, -0.19 if both else 0), (True, 0.19)):
            if spin and not both:
                continue
            v, colour = loss(n, spin), SLOW if spin else "#1D4ED8"
            x = f.x(n + off)
            if abs(v) > 0.01:
                a, b = sorted((f.y(0), f.y(v)))
                c.rounded_rect(x - 0.17, a, x + 0.17, b, 0.01, fill=tint(colour, 0.5), color=colour, width=1.0)
            else:
                c.segment((x - 0.17, f.y(0)), (x + 0.17, f.y(0)), color=colour, width=2.4)
        c.label((f.x(n), 0.4), f"d^{{{n}}}", pos="center", gap=0)
    c.text((0.2, 7.0), STRUT + r"loss in $\Delta/10$", pos="right", gap=0)
    for x, word, colour in ((5.2, "high spin, or no choice", "#1D4ED8"), (10.6, "low spin", SLOW)):
        c.rounded_rect(x, 6.87, x + 0.35, 7.13, 0.01, fill=tint(colour, 0.5), color=colour, width=1.0)
        c.text((x + 0.5, 7.0), STRUT + word, pos="right", gap=0, color=colour)


ROW = (("Mn", 2.74), ("Fe", 4.26), ("Co", 5.5), ("Ni", 7.32), ("Cu", 10.5))


@figure("i2-12-nickel-humps-again", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two graphs for manganese to copper. Left the barrier of the exchange of water: 31, 35, 36, 47 and 17 kJ/mol, highest at nickel and lowest at "
            "copper. Right the logarithm of the constant for the first en: 2.74, 4.26, 5.5, 7.32 and 10.5, highest at copper.")
def nickel(c):
    page(c, FULL, 2.5)
    heights = [barrier(WATER[m + "2+"][2]) for m, _ in ROW]
    assert [round(h) for h in heights] == [31, 35, 36, 47, 17] and max(heights) == heights[3] and min(heights) == heights[4]
    for x0, values, top, ticks, title, colour, form in ((1.1, heights, 60, (0, 20, 40, 60), "barrier in kJ/mol: how long", SLOW, "{:.0f}"),
                                                       (7.9, [k for _, k in ROW], 12, (0, 4, 8, 12), r"$\log K_1$ for en: how strong", "#1D4ED8", "{:g}")):
        f = Frame(c, x0, 0.95, x0 + 5.3, 5.45, (0.4, 5.6), (0, top))
        f.axes((), ticks, "", title)
        pts = [(k + 1, v) for k, v in enumerate(values)]
        c.path([f.at(*p) for p in pts], color=colour, width=1.4)
        f.dots(pts, r=0.12, fill=colour, color=colour)
        for (k, v), (m, _) in zip(pts, ROW):
            low, near = form == "{:.0f}" and k == 5, form == "{:g}" and k == 4
            c.label((f.x(k) - (0.42 if near else 0), f.y(v) + (-0.35 if low else 0.33)), form.format(v), pos="center", gap=0, size="footnotesize", tick=True)
            c.label((f.x(k), f.low - 0.35), rf"\mathrm{{{m}^{{2+}}}}", pos="center", gap=0)


@figure("i2-12-chromium-two-and-three", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Left chromium(III): three electrons on the lower shelf, none above, slow, 4.8 days. Right chromium(II): three below and one above, fast, less "
            "than 8 nanoseconds.")
def chromium(c):
    page(c, FULL, 2.2)
    for x, n, word, says, colour in ((3.4, 3, r"\mathrm{Cr^{3+}},\ d^3", "slow: 4.8 days", SLOW), (10.0, 4, r"\mathrm{Cr^{2+}},\ d^4", "fast: less than 8 ns", FAST)):
        shelves(c, x, 1.55, 1.75, n, "high", names=True, w=0.62, side=0.7)
        c.label((x, 5.15), word, pos="center", gap=0)
        c.text((x, 0.6), STRUT + says, gap=0, color=colour)
    c.arrow((5.75, 2.45), (7.0, 2.45), color="ink", width=1.6)
    c.text((6.37, 2.85), STRUT + "one electron", gap=0, color="mutedtext")


@figure("i2-12-trick-with-an-electron", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Three steps. 1: a slow chromium(III) ion with six old ligands meets a chromium(II) ion, and an electron goes over. 2: the first ion is "
            "chromium(II) now and fast, and has changed all its ligands. 3: it gives the electron to the next chromium(III) ion and is slow again, with new "
            "ligands.")
def trick(c):
    page(c, FULL, 2.7)
    y = 3.75
    for k, (title, charge, hue_, says, tone) in enumerate((("1. an electron comes", "3+", OLD, "slow", SLOW), ("2. the ligands change", "2+", NEW, "fast", FAST),
                                                          ("3. the electron goes on", "3+", NEW, "slow again", SLOW))):
        x0 = 0.15 + 4.5 * k
        panel(c, x0, 0.9, x0 + 4.15, 6.55)
        c.text((x0 + 2.07, 6.1), STRUT + title, gap=0)
        x = x0 + 1.35
        flat(c, x, y, 1.0, [hue_] * 6, word="Cr", hub=0.36)
        c.label((x, y + 1.5), rf"\mathrm{{Cr^{{{charge}}}}}", pos="center", gap=0)
        c.text((x, y - 1.6), STRUT + says, gap=0, color=tone)
        if k != 1:
            c.circle((x0 + 3.45, y), 0.38, fill="#CBD5E1", color=EDGE, width=1.0)
            c.label((x0 + 3.45, y + 0.72), r"\mathrm{Cr^{2+}}" if k == 0 else r"\mathrm{Cr^{3+}}", pos="center", gap=0)
            a, b = (x0 + 3.0, x0 + 2.55) if k == 0 else (x0 + 2.5, x0 + 2.98)
            c.arrow((a, y - 0.75), (b, y - 0.75), color="ink", width=1.5)
            c.label(((a + b) / 2, y - 1.08), r"\mathrm{e^{-}}", pos="center", gap=0)
    for x, word, hue_ in ((3.7, "old ligand", OLD), (7.6, "new ligand", NEW)):
        dot(c, (x, 0.42), hue_, 0.14)
        c.text((x + 0.3, 0.42), STRUT + word, pos="right", gap=0, color=hue_)
