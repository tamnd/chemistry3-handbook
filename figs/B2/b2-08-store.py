"""B2, Chapter 8, Section 1: the bird, the three views, two stores, electrons for each carbon atom, and the check."""

from _b2_08 import ELECTRON, FAT, FULL, PALE, SMALL, SUGAR, WATER, bar, figure, lines, page, say, tint
from _b2_plot import Plot
from chb.figlib import BACK, FILL

YELLOW = "#EAB308"                                    # the fat of the bird and the oil in the pan


def curve(points, closed=True, n=9):
    """A smooth line through the points (Catmull and Rom)."""
    m, out = len(points), []
    for k in range(m if closed else m - 1):
        a, b, d, e = (points[j % m] if closed else points[min(max(j, 0), m - 1)] for j in (k - 1, k, k + 1, k + 2))
        for i in range(n):
            t = i / n
            out.append(tuple(0.5 * (2 * b[z] + (d[z] - a[z]) * t + (2 * a[z] - 5 * b[z] + 4 * d[z] - e[z]) * t * t + (3 * b[z] - a[z] - 3 * d[z] + e[z]) * t ** 3)
                             for z in (0, 1)))
    return out if closed else [*out, points[-1]]


@figure("b2-08-opening-bird", size=(FULL, 2.9), kind="drawing",
        alt="A wader with long legs and a long, thin bill stands at the edge of the sea. The part of its body that is fat is yellow. Beside it is a square of 100 small fields, and 55 of them are yellow.")
def opening(c):
    page(c, FULL, 2.9)
    c.polygon([(0.1, 1.15), (8.9, 1.15), (8.9, 2.75), (0.1, 2.75)], fill=tint(WATER, 0.8), color=None, layer=BACK)
    c.polygon([(0.1, 2.75), (8.9, 2.75), (8.9, 7.2), (0.1, 7.2)], fill="#F8FAFC", color=None, layer=BACK)
    c.polygon(curve([(0.1, 1.5), (2.2, 1.35), (4.4, 1.6), (6.8, 1.3), (8.9, 1.5)], False) + [(8.9, 0.15), (0.1, 0.15)], fill="#E7DCC4", color=None, layer=BACK)
    for x, y, r in ((0.7, 2.3, 0.7), (6.8, 2.2, 0.9), (2.6, 2.5, 0.6), (7.3, 1.75, 0.8)):
        c.segment((x, y), (x + r, y), color=tint(WATER, 0.35), width=0.8)
    # the legs
    for hip, knee, foot in (((3.7, 3.35), (3.62, 2.2), (3.72, 0.95)), ((4.15, 3.3), (4.3, 2.15), (4.2, 0.8))):
        c.path([hip, knee, foot], color="#4B5563", width=2.0)
        for u, v in ((0.32, -0.05), (0.27, -0.18), (-0.14, -0.04)):
            c.segment(foot, (foot[0] + u, foot[1] + v), color="#4B5563", width=1.3)
    # the body: head and bill at the right, tail at the left
    body = curve([(1.55, 3.75), (2.3, 3.45), (3.2, 3.15), (4.2, 3.1), (5.05, 3.5), (5.4, 4.15), (5.55, 4.75), (5.85, 5.15), (6.25, 5.3), (6.38, 5.6),
                  (6.1, 5.92), (5.65, 5.95), (5.25, 5.7), (4.95, 5.2), (4.5, 4.9), (3.7, 4.8), (2.8, 4.5), (2.0, 4.0)])
    c.polygon(body, fill="#D6B48A", color="#6B4F2A", width=1.3, layer=FILL)
    c.polygon(curve([(2.55, 3.55), (3.3, 3.28), (4.2, 3.22), (4.95, 3.58), (5.27, 4.2), (4.9, 4.42), (4.1, 4.12), (3.2, 3.95)]), fill=tint(YELLOW, 0.25), color=YELLOW, width=0.9)
    c.path(curve([(4.85, 4.75), (4.0, 4.6), (3.0, 4.3), (1.3, 3.72)], False), color="#6B4F2A", width=1.6)
    for k in range(4):
        c.path(curve([(4.4 - 0.55 * k, 4.62 - 0.13 * k), (3.8 - 0.55 * k, 4.38 - 0.13 * k), (3.1 - 0.45 * k, 4.22 - 0.13 * k)], False), color="#6B4F2A", width=0.7)
    c.path(curve([(6.33, 5.52), (7.2, 5.42), (8.1, 5.58)], False), color="#7C2D12", width=2.4)
    c.circle((5.98, 5.66), 0.07, fill="#111827", color="#111827", width=0.5)
    # 100 fields
    x0, y0, s = 9.55, 2.45, 0.345
    for k in range(100):
        a = (x0 + s * (k % 10), y0 + s * (k // 10))
        bar(c, a, (a[0] + 0.86 * s, a[1] + 0.86 * s), YELLOW if k < 55 else "#A98B63", 0.25 if k < 55 else 0.6, 0.5)
    say(c, x0 + 5 * s, 6.55, "100 parts of its mass", size=SMALL)
    say(c, x0 + 5 * s, 1.95, "55 are fat", color="#A16207")
    say(c, x0 + 5 * s, 1.35, "45 do the flying", size=SMALL)


def zigzag(c, x, y, n, b=0.24, color="ink", width=1.0, way=1):
    p = [(x + way * 0.866 * b * k, y - (b / 2 if k % 2 else 0)) for k in range(n)]
    c.path(p, color=color, width=width)
    return p


def fat(c, x, y, n=9, b=0.24, way=1, **kw):
    """A fat as a small sign: the glycerol as a short stroke and three tails."""
    c.segment((x, y - 0.36), (x, y + 0.24), color="#B91C1C", width=2.4)
    for j in (-1, 0, 1):
        zigzag(c, x, y + 0.3 * j, n, b, way=way, **kw)


@figure("b2-08-three-views-fat", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. Seen: a pan with a layer of clear yellow oil. Molecules: many molecules, each with a short red stroke and three long tails, lie side by side without water between them. Written: the acid with 16 carbon atoms takes 23 molecules of oxygen, and 23 times 4 are 92 electrons.")
def views(c):
    page(c, FULL, 2.7)
    for k, t in enumerate(("what the eye sees", "what the molecules do", "how we write it")):
        c.rounded_rect(0.1 + 4.45 * k, 0.1, 4.4 + 4.45 * k, 6.0, 0.12, color=PALE, width=0.8)
        say(c, 2.25 + 4.45 * k, 6.4, t, color="mutedtext")
    # the pan
    c.polygon([(0.5, 3.9), (0.75, 2.75), (3.05, 2.75), (3.3, 3.9)], fill="#E5E7EB", color="#374151", width=1.6)
    c.polygon([(0.62, 3.4), (0.75, 2.8), (3.05, 2.8), (3.18, 3.4)], fill=tint(YELLOW, 0.35), color=YELLOW, width=0.8)
    c.path([(3.28, 3.8), (4.2, 4.15)], color="#374151", width=4.0)
    for x in (1.2, 1.9, 2.5):
        c.circle((x, 3.08), 0.05, fill="white", color="#CA8A04", width=0.5)
    lines(c, 2.25, 1.15, ["A clear oil.", "It takes in no water."], size=SMALL, line=0.4)
    # the molecules
    for j in range(4):
        y = 5.35 - 1.02 * j
        fat(c, 4.95 + 0.12 * (j % 2), y, 9)
        fat(c, 8.6 - 0.1 * (j % 2), y - 0.08, 9, way=-1)
    lines(c, 6.7, 1.15, ["Three long tails", "on a short piece."], size=SMALL, line=0.4)
    # the count
    X = 11.15
    say(c, X, 5.25, r"$\mathrm{C_{16}H_{32}O_2}$")
    say(c, X, 4.65, r"needs $23\,\mathrm{O_2}$")
    say(c, X, 3.75, r"$23 \times 4 = 92$", color=ELECTRON)
    say(c, X, 3.25, "electrons", color=ELECTRON)
    say(c, X, 2.4, r"$92/16 = 5.75$ for each C", size=SMALL)
    lines(c, X, 1.15, ["We count what it can", "still give to oxygen."], size=SMALL, line=0.4)


@figure("b2-08-two-stores", size=(FULL, 2.3), kind="graph",
        alt="Bars for the heat of one gram in kilojoules. Dry glycogen 17.5. Glycogen with its water between 3.5 and 4.4. Fat tissue between 23 and 35. Pure palmitic acid 38.9.")
def stores(c):
    page(c, FULL, 2.3)
    p = Plot(c, (4.1, 1.15, 12.7, 5.55), (0, 40), (0, 4))
    p.axes(range(0, 41, 10), (), "heat of one gram, kJ", "", left=True)
    wet, tissue = (17.5 / 5, 17.5 / 4), (0.61 * 37, 0.94 * 37)
    for k, (t, lo, hi, ink, said) in enumerate((("dry glycogen", 17.5, 17.5, SUGAR, "17.5"), ("glycogen with water", *wet, SUGAR, f"{wet[0]:.1f} to {wet[1]:.1f}"),
                                                ("fat tissue", *tissue, FAT, f"{tissue[0]:.0f} to {tissue[1]:.0f}"), ("pure palmitic acid", 38.9, 38.9, FAT, "38.9"))):
        y = 3.5 - k
        bar(c, p.at(0, y - 0.28), p.at(lo, y + 0.28), ink, 0.6)
        if hi > lo:
            a, b = p.at(lo, y - 0.28), p.at(hi, y + 0.28)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="white", color=ink, width=1.0, dash="dashed")
        say(c, 3.9, p.v(y), t, "left")
        say(c, p.u(hi) + 0.15 if hi < 38 else p.u(hi) - 0.15, p.v(y), said, "right" if hi < 38 else "left", size=SMALL)


FUELS = ((r"a $\mathrm{CH_2}$ in a chain", 1, 2, 0), (r"ethanol, $\mathrm{C_2H_6O}$", 2, 6, 1), (r"palmitic acid, $\mathrm{C_{16}H_{32}O_2}$", 16, 32, 2),
         (r"acetic acid, $\mathrm{C_2H_4O_2}$", 2, 4, 2), (r"glucose, $\mathrm{C_6H_{12}O_6}$", 6, 12, 6), (r"citric acid, $\mathrm{C_6H_8O_7}$", 6, 8, 7))


@figure("b2-08-electrons-per-carbon", size=(FULL, 2.5), kind="graph",
        alt="Bars for the electrons that one carbon atom can still give to oxygen, computed from the formulas. A CH2 group in a chain 6. Ethanol 6. Palmitic acid 5.75. Acetic acid 4. Glucose 4. Citric acid 3.")
def electrons(c):
    page(c, FULL, 2.5)
    p = Plot(c, (4.6, 1.15, 12.4, 6.2), (0, 6.6), (0, 6))
    p.axes(range(7), (), "electrons for each carbon atom", "")
    for k, (t, n, h, o) in enumerate(FUELS):
        e = (4 * n + h - 2 * o) / n
        y = 5.5 - k
        bar(c, p.at(0, y - 0.28), p.at(e, y + 0.28), ELECTRON, 0.85 if k == 0 else 0.6)
        say(c, 4.4, p.v(y), t, "left", size=SMALL)
        say(c, p.u(e) + 0.15, p.v(y), f"{e:g}", "right", size=SMALL)


@figure("b2-08-check-which-store", size=(FULL, 1.8), kind="graph",
        alt="Three bars without names for the mass that holds 1000 kilojoules. The first is 257 grams, the second 57 grams and the third 34 grams.")
def check(c):
    page(c, FULL, 1.8)
    p = Plot(c, (1.6, 1.1, 12.4, 4.25), (0, 300), (0, 3))
    p.axes(range(0, 301, 50), (), "mass that holds 1000 kJ, g", "")
    for k, m in enumerate((1000 / (17.5 / 4.5), 1000 / 17.5, 1000 / (0.8 * 37))):
        y = 2.5 - k
        bar(c, p.at(0, y - 0.28), p.at(m, y + 0.28), FAT, 0.7)
        say(c, 1.4, p.v(y), "ABC"[k], "left")
        say(c, p.u(m) + 0.15, p.v(y), f"{m:.0f}", "right", size=SMALL)

