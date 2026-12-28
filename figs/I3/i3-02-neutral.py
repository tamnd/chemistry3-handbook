"""I3, Chapter 2, Section 2: the count with neutral pieces. fig:ctn-cut-halves, fig:ctn-tiles, fig:ctn-four-lines, fig:ctn-chloride, fig:ctn-build,
fig:ctn-twelve, fig:ctn-check-mistake."""

import math

from _i3 import (
    CARBON,
    CHLORINE,
    DISC,
    EDGE,
    GIFT,
    METAL,
    SHORE,
    SOFT,
    bold,
    ce,
    gift,
    own,
    page,
    panel,
    say,
    sheet,
    wide,
)
from _i3_complex import SIX, add, draw, laid, star, unit
from _i3_numbers import PLATINUM_PAIR, RING_MANGANESE

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def ball(c, x, y, word, r=0.42, fill=DISC, hue=EDGE):
    c.circle((x, y), r, fill=fill, color=hue, width=1.1)
    c.label((x, y), rf"\mathrm{{{word}}}", pos="center", gap=0)


@figure("i3-02-cut-in-equal-halves", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Two bonds are cut. Left a metal and carbon monoxide: both dots of the pair go with carbon monoxide. Right a metal and a methyl group: one open dot "
            "stays with the metal, and one filled dot goes with the methyl group.")
def halves(c):
    page(c, FULL, 2.2)
    for x0, title, group, two in ((0.1, "carbon monoxide", "CO", True), (6.8, "methyl group", "CH_3", False)):
        panel(c, x0, 0.1, x0 + 6.55, 5.45, title)
        y = 3.95
        ball(c, x0 + 1.75, y, "M")
        ball(c, x0 + 4.45, y, group, 0.5, tint(CARBON, 0.72), CARBON)
        c.segment((x0 + 2.2, y), (x0 + 3.92, y), color="light", width=9)
        if two:
            gift(c, x0 + 3.0, y, 2)
        else:
            own(c, x0 + 3.0, y, 1)
            gift(c, x0 + 3.2, y, 1)
        cut = x0 + (2.6 if two else 3.1)
        c.segment((cut, y - 0.45), (cut, y + 0.45), color="ink", width=1.3, dash="dashed")
        c.arrow((x0 + 3.1, 3.3), (x0 + 3.1, 2.55), color="mutedtext", width=1.0)
        y = 1.85
        ball(c, x0 + 1.35, y, "M")
        ball(c, x0 + 5.0, y, group, 0.5, tint(CARBON, 0.72), CARBON)
        if two:
            gift(c, x0 + 4.05, y, 2)
        else:
            own(c, x0 + 1.95, y, 1)
            gift(c, x0 + 4.24, y, 1)
        say(c, x0 + 3.27, 0.95, "it takes the pair: it had brought 2" if two else "one goes, one stays: it had brought 1")
        say(c, x0 + 3.27, 0.45, bold("L" if two else "X"))


def tile(c, x, y, w, h, n, names, draw_it):
    c.rounded_rect(x, y, x + w, y + h, 0.1, color=SHORE, width=1.0, fill="white")
    draw_it(x + w / 2, y + h - 1.0)
    gift(c, x + w / 2 - wide(n) / 2, y + 0.92, n)
    say(c, x + w / 2, y + 0.42, names)


@figure("i3-02-what-each-neighbour-brings", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Tiles with neighbours and filled dots. One dot: hydrogen, chlorine, methyl. Two dots: carbon monoxide, phosphine, amine, water, ethene. Three: "
            "allyl. Five: the ring Cp. Six: benzene.")
def tiles(c):
    page(c, FULL, 2.75)
    say(c, 0.1, 6.7, bold("X brings 1"), pos="right")
    say(c, 4.75, 6.7, bold("L brings 2"), pos="right")

    def word(t):
        return lambda x, y: say(c, x, y, t, size="normalsize")
    for k, t in enumerate(("H", "Cl", r"$\mathrm{CH_3}$")):
        tile(c, 0.1 + 1.5 * k, 3.5, 1.4, 2.85, 1, ("hydrogen", "chlorine", "methyl")[k], word(t))
    names = ("carbon\\ monoxide", "phosphine", "amine", "water")
    for k, t in enumerate(("CO", r"$\mathrm{PR_3}$", r"$\mathrm{NR_3}$", r"$\mathrm{H_2O}$")):
        tile(c, 4.75 + 2.13 * k, 3.5, 2.0, 2.85, 2, names[k] if k else "", word(t))
    say(c, 4.75 + 1.0, 4.04, "carbon")
    say(c, 4.75 + 1.0, 3.72, "monoxide")

    def ethene(x, y):
        c.segment((x - 0.35, y + 0.06), (x + 0.35, y + 0.06), color=CARBON, width=1.8)
        c.segment((x - 0.35, y - 0.06), (x + 0.35, y - 0.06), color=CARBON, width=1.8)
        for s in (-1, 1):
            for t in (-1, 1):
                c.segment((x + 0.35 * s, y), (x + 0.6 * s, y + 0.3 * t), color=CARBON, width=1.4)

    def allyl(x, y):
        pts = [(x - 0.6, y - 0.2), (x, y + 0.18), (x + 0.6, y - 0.2)]
        c.path(pts, color=CARBON, width=1.8)
        c.path([(a, b - 0.17) for a, b in pts], color=CARBON, width=1.1, dash="dashed")

    def polygon(n):
        def f(x, y, r=0.55):
            pts = [(x + r * math.cos(math.radians(90 + 360 * k / n)), y + r * math.sin(math.radians(90 + 360 * k / n))) for k in range(n)]
            c.polygon(pts, fill=tint(CARBON, 0.88), color=CARBON, width=1.6)
            c.circle((x, y), 0.52 * r, fill=None, color=CARBON, width=1.0)
        return f
    y, h = 0.1, 2.75
    say(c, 0.1, y + 2.35, bold("flat neighbours"), pos="right")
    say(c, 0.1, y + 1.75, "bring all electrons", pos="right")
    say(c, 0.1, y + 1.3, "of their $\\pi$ cloud", pos="right")
    for k, (n, name, f) in enumerate(((2, "ethene, L", ethene), (3, r"allyl, $\eta^3$", allyl), (5, r"Cp, $\eta^5$", polygon(5)), (6, r"benzene, $\eta^6$", polygon(6)))):
        tile(c, 3.75 + 2.4 * k, y, 2.25, h, n, name, f)


@figure("i3-02-count-in-four-lines", size=(FULL, 2.1), aspect="auto", kind="molecule-3d",
        alt="Left a molecule from a crystal: manganese with a flat ring of five carbon atoms above and three carbon monoxide below. Right a sheet with four lines: "
            "7, 5 and 6, 0, 0, and the total 18.")
def lines(c):
    page(c, FULL, 2.1)
    atoms, bonds = RING_MANGANESE
    mid = tuple(sum(atoms[k][1][i] for k in range(1, 6)) / 5 for i in range(3))
    front = (1.786, -0.159, 0.139)
    up = mid
    right = (up[1] * front[2] - up[2] * front[1], up[2] * front[0] - up[0] * front[2], up[0] * front[1] - up[1] * front[0])
    draw(c, (3.1, 2.75), laid(RING_MANGANESE, (0, 0, 0), right, up), 22, 14, 0.72, size=0.95)
    say(c, 5.1, 4.35, r"five atoms hold: $\eta^5$", pos="right", color="mutedtext", size="footnotesize")
    say(c, 3.1, 0.28, ce("CpMn(CO)3"))
    sheet(c, 8.0, 4.75, bold("neutral pieces"), (("metal, group 7", "7"), ("ring 5, three CO 6", "11"), ("bonds to metals", "0"), ("charge", "0")), w=5.2, h=0.62, total="18")


@figure("i3-02-chloride-has-two-jobs", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Two platinum atoms with two chlorine atoms between them. Each platinum has an ethene and a chlorine at the end. In the bridge each chlorine has a line "
            "to one metal, 233 pm, and an arrow to the other, 237 pm.")
def chloride(c):
    page(c, FULL, 3.0)
    k, o = 1.12, (6.73, 4.5)
    way = lambda j: PLATINUM_PAIR[0][j][1]
    mid = tuple(u / 2 for u in way(6))
    ethene, end = unit(way(4)), unit(way(1))
    mol = laid(PLATINUM_PAIR, mid, add(ethene, end), add(ethene, end, -1))
    at = [(o[0] + k * p[1], o[1] + k * p[2]) for _, p in mol.atoms]
    # 0 Pt, 1 Cl end, 2 Cl long, 3 Cl short, 4 5 ethene; 6 Pt, 7 Cl end, 8 9 ethene. 0-3 and 6-2 are the shorter ones of the bridge
    r = 0.36

    def line(a, b, hue="ink", arrow=False, width=1.7):
        d = math.dist(at[a], at[b])
        u = ((at[b][0] - at[a][0]) / d, (at[b][1] - at[a][1]) / d)
        p, q = (at[a][0] + r * u[0], at[a][1] + r * u[1]), (at[b][0] - r * u[0], at[b][1] - r * u[1])
        (c.arrow if arrow else c.segment)(p, q, color=hue, width=width)
    for m, end, x, l in ((0, 1, 3, 2), (6, 7, 2, 3)):
        line(m, end)
        line(m, x)
        line(l, m, CHLORINE, True, 1.9)
    for m, a, b in ((0, 4, 5), (6, 8, 9)):
        mid = tuple((u + v) / 2 for u, v in zip(at[a], at[b], strict=True))
        s = 1 if mid[0] > at[m][0] else -1
        d = math.dist(mid, at[m])
        u = ((mid[0] - at[m][0]) / d, (mid[1] - at[m][1]) / d)
        c.arrow((mid[0] - 0.08 * u[0], mid[1] - 0.08 * u[1]), (at[m][0] + r * u[0], at[m][1] + r * u[1]), color=GIFT, width=1.9)
        n = (-u[1], u[0])
        for t in (-1, 1):
            c.circle((mid[0] + t * 0.5 * n[0] + 0.1 * u[0], mid[1] + t * 0.5 * n[1] + 0.1 * u[1]), 0.15, fill=tint(CARBON, 0.62), color=CARBON, width=1.0)
        for t in (-0.05, 0.05):
            c.segment((mid[0] + 0.35 * n[0] + (0.1 + t) * u[0], mid[1] + 0.35 * n[1] + (0.1 + t) * u[1]),
                      (mid[0] - 0.35 * n[0] + (0.1 + t) * u[0], mid[1] - 0.35 * n[1] + (0.1 + t) * u[1]), color=CARBON, width=1.5)
        say(c, mid[0] + s * 0.55, mid[1] + 0.05, "ethene", pos="right" if s > 0 else "left")
    for j in (0, 6):
        ball(c, *at[j], "Pt", r)
    for j in (1, 2, 3, 7):
        ball(c, *at[j], "Cl", r, tint(CHLORINE, 0.72), CHLORINE)
    pairs = ((0, 1, "226"), (0, 3, "233"), (0, 2, "237"), (6, 7, "226"), (6, 2, "233"), (6, 3, "237"))
    for a, b, t in pairs:
        m = ((at[a][0] + at[b][0]) / 2, (at[a][1] + at[b][1]) / 2)
        d = math.dist(at[a], at[b])
        n = ((at[b][1] - at[a][1]) / d, (at[a][0] - at[b][0]) / d)
        s = math.copysign(0.42, n[1] * (m[1] - o[1]))                   # away from the middle, up or down
        c.label((m[0] + s * n[0], m[1] + s * n[1]), t, pos="center", gap=0, size="footnotesize", math=False)
    c.segment((1.2, 0.85), (2.0, 0.85), color="ink", width=1.7)
    say(c, 2.15, 0.85, "X: brings 1", pos="right")
    c.arrow((5.2, 0.85), (6.0, 0.85), color=CHLORINE, width=1.9)
    say(c, 6.15, 0.85, "L: a lone pair, brings 2", pos="right")
    say(c, 13.3, 0.85, "numbers in pm", pos="left", color="mutedtext")
    say(c, 6.73, 0.3, "for each platinum: $10 + 2 + 1 + 1 + 2 = 16$")


@figure("i3-02-build-a-count", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Four steps from left to right. Manganese has 7 open dots. With hydrogen it has 8, with three carbon monoxide 14, with five it has 18. A bar under each "
            "step fills up to a line at 18.")
def build(c):
    page(c, FULL, 2.15)
    steps = ((None, 0, "7"), ("H", 0, "7 + 1 = 8"), ("H", 3, "8 + 6 = 14"), ("H", 5, "14 + 4 = 18"))
    order = [(0, 1, 0), (0, -1, 0), (0, 0, -1), (1, 0, 0), (-1, 0, 0)]
    for k, (h, n, words) in enumerate(steps):
        x = 1.75 + 3.33 * k
        mol = star("Mn", order[:n], 1.86)
        if h:
            mol.atom("H", (0, 0, 1.6), 0)
        draw(c, (x, 4.0), mol, 28, 16, 0.42, letters=("H",))
        say(c, x, 2.0, f"${words}$" if k else "$7$")
        total = (7, 8, 14, 18)[k]
        c.rounded_rect(x - 1.35, 1.0, x + 1.35, 1.35, 0.04, color=SHORE, width=0.8, fill="white")
        c.rounded_rect(x - 1.35, 1.0, x - 1.35 + 2.7 * total / 18, 1.35, 0.04, color=METAL, width=0.8, fill=tint(GIFT, 0.55))
        say(c, x, 0.55, f"{18 - total} missing" if total < 18 else bold("full: 18"))
        if k < 3:
            c.arrow((x + 1.5, 4.0), (x + 1.85, 4.0), color="mutedtext", width=1.2)


TWELVE = ("[Ti(CO)6]^2-", "[Co(CO)4]^-", "CH3Mn(CO)5", "Cp2Fe", "(C6H6)Cr(CO)3", "CpMo(CO)3CH3", "[Rh(CO)2I2]^-", "RhCl(PPh3)3", "IrH2Cl(CO)(PPh3)2",
          "Cp2ZrCl2", "W(CO)3(P(C6H11)3)2", "Cp2Co")


@figure("i3-02-twelve-complexes", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Twelve cards with formulas and an empty line for the total on each.")
def twelve(c):
    page(c, FULL, 2.2)
    w, h = 4.3, 1.25
    for k, f in enumerate(TWELVE):
        x, y = 0.1 + (w + 0.18) * (k % 3), 4.2 - (h + 0.1) * (k // 3)
        c.rounded_rect(x, y, x + w, y + h, 0.08, color=SHORE, width=1.0, fill=SOFT if k % 2 else "white")
        say(c, x + 0.18, y + h - 0.32, str(k + 1), pos="right", color="mutedtext")
        say(c, x + 0.62, y + h - 0.34, ce(f), pos="right")
        say(c, x + w - 0.2, y + 0.32, r"total \underline{\hspace{1.1cm}}", pos="left")


@figure("i3-02-check-find-the-mistake", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Left the ion with platinum, three chlorides and ethene, with the charge one minus. Right a sheet: metal 10, neighbours 3 and 2, bonds to metals 0, "
            "charge minus 1, total 14.")
def mistake(c):
    page(c, FULL, 1.95)
    o = (3.2, 2.45)
    for a, b in ((0, 1.25), (180, 1.25), (270, 1.25)):
        p = (o[0] + b * math.cos(math.radians(a)), o[1] + b * math.sin(math.radians(a)))
        c.segment(o, p, color="ink", width=1.7)
        ball(c, *p, "Cl", 0.36, tint(CHLORINE, 0.72), CHLORINE)
    c.segment(o, (3.2, 3.6), color="ink", width=1.7)
    for d in (-0.05, 0.05):
        c.segment((2.85, 3.68 + d), (3.55, 3.68 + d), color=CARBON, width=1.5)
    for s in (-1, 1):
        c.circle((3.2 + 0.45 * s, 3.68), 0.15, fill=tint(CARBON, 0.62), color=CARBON, width=1.0)
    ball(c, *o, "Pt", 0.42)
    say(c, 3.9, 3.7, "ethene", pos="right")
    for x, s in ((1.2, 1), (5.2, -1)):
        c.path([(x + 0.15 * s, 4.25), (x, 4.25), (x, 0.65), (x + 0.15 * s, 0.65)], color="ink", width=1.1)
    c.label((5.3, 4.2), "-", pos="right", gap=0, size="normalsize")
    sheet(c, 7.2, 4.65, bold("neutral pieces"), (("metal, group 10", "$10$"), ("three Cl 3, ethene 2", "$5$"), ("bonds to metals", "$0$"), ("charge", "$-1$")), w=5.6, h=0.62,
          total="14")


