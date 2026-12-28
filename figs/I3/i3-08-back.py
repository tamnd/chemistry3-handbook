"""I3, Chapter 8, Section 5: the way back and the walk. fig:mig-backwards, fig:mig-which-way, fig:mig-walks, fig:mig-mixture,
fig:mig-check-stops, fig:mig-scrambles."""

from _i3 import CARBON, EMPTY, GIFT, HYDROGEN, METAL, OTHER, SHORE, SOFT, bold, page, panel, say
from _i3_08 import beside, chain, metal, mixture

from chb.figlib import FULL, figure, tint


def ball(c, p, word, hue=CARBON, r=0.24):
    c.circle(p, r, fill=tint(hue, 0.75), color=hue, width=1.0)
    say(c, *p, rf"$\mathrm{{{word}}}$", size="footnotesize")


def both(c, a, b, y, width=1.5):
    c.arrow((a, y + 0.09), (b, y + 0.09), color=GIFT, width=width)
    c.arrow((b, y - 0.09), (a, y - 0.09), color=HYDROGEN, width=width)


@figure("i3-08-film-backwards", size=(FULL, 2.1), aspect="auto", kind="mechanism",
        alt="Four frames with arrows in both directions. A metal with an ethyl group and an empty place, a hydrogen atom of the second carbon atom that comes near the metal, "
            "four atoms in one plane, and a metal with a hydrogen atom and ethene.")
def film(c):
    page(c, FULL, 2.1)
    y, h = 1.6, 1.7
    c.arrow((0.4, 4.95), (13.1, 4.95), color=GIFT, width=1.6)
    say(c, 6.7, 5.2, "beta elimination: the count grows by two", color=GIFT, size="footnotesize")
    c.arrow((13.1, 0.55), (0.4, 0.55), color=HYDROGEN, width=1.6)
    say(c, 6.7, 0.22, "insertion: the count falls by two", color=HYDROGEN, size="footnotesize")
    for k in range(4):
        x = 0.75 + 3.6 * k
        m, a, b = (x, y), (x + 1.45, y), (x + 1.45, y + h)
        hy = ((x + 0.72, y + h + 0.3), (x + 0.5, y + 1.25), (x + 0.12, y + 1.5), (x, y + 1.5))[k]
        ways = ([(m, a, 0), (a, b, 0), (b, hy, 0)], [(m, a, 0), (a, b, 0), (b, hy, 0), (hy, m, 1)],
                [(m, a, 1), (a, b, 0), (b, hy, 1), (hy, m, 1)], [(a, b, 0), (hy, m, 0)])[k]
        for p, q, broken in ways:
            c.segment(p, q, color=HYDROGEN if broken else CARBON, width=1.5, dash="dashed" if broken else "solid")
        if k > 1:
            beside(c, a, b, HYDROGEN if k == 2 else CARBON, 1.4, m, short=0.18)
        if k == 3:
            c.segment(m, (a[0] - 0.12, y + h / 2), color=SHORE, width=1.2, dash="dashed")
        if k == 0:
            c.rounded_rect(x - 0.45, y + 0.72, x + 0.45, y + 1.2, 0.2, color=EMPTY, width=1.2, dash="dashed")
            say(c, x, y + 0.96, "empty", color=EMPTY, size="footnotesize")
        metal(c, m)
        ball(c, a, "C")
        ball(c, b, "C")
        ball(c, hy, "H", HYDROGEN, 0.2)
        if k < 3:
            both(c, x + 1.95, x + 2.75, y + 0.85)


@figure("i3-08-which-way-wins", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three rising lines of the free energy of insertion against the temperature. They cross zero at 308, 462 and 615 kelvin. Below zero insertion wins, above "
            "zero elimination.")
def wins(c):
    page(c, FULL, 2.6)
    x0, y0, w, h = 1.4, 1.05, 8.6, 5.0
    fx, fy = (lambda t: x0 + w * (t - 200) / 500), (lambda g: y0 + h * (g + 60) / 120)
    c.rounded_rect(x0, fy(0), x0 + w, fy(60), 0.01, color=None, fill=tint(GIFT, 0.93))
    c.rounded_rect(x0, fy(-60), x0 + w, fy(0), 0.01, color=None, fill=tint(HYDROGEN, 0.93))
    for g in range(-60, 61, 20):
        c.segment((x0, fy(g)), (x0 + w, fy(g)), color="ink" if g == 0 else "light", width=1.1 if g == 0 else 0.6)
        say(c, x0 - 0.12, fy(g), f"${g}$", pos="left", size="footnotesize")
    c.segment((x0, y0), (x0, y0 + h), width=1.0)
    for t in range(200, 701, 100):
        c.segment((fx(t), y0), (fx(t), y0 - 0.08), width=0.9)
        say(c, fx(t), y0 - 0.3, str(t), size="footnotesize")
    say(c, x0 + w / 2, y0 - 0.72, "temperature in K", size="footnotesize")
    say(c, x0, y0 + h + 0.3, r"$\Delta G$ of insertion in kJ/mol", pos="right", size="footnotesize")
    for heat, dash in ((-40, "solid"), (-60, "dashed"), (-80, "dotted")):
        g = lambda t, q=heat: q + 0.13 * t
        lo, hi = 200, min(700, (60 - heat) / 0.13)
        c.segment((fx(lo), fy(g(lo))), (fx(hi), fy(g(hi))), color=METAL, width=2.0, dash=dash)
        zero = -heat / 0.13
        c.circle((fx(zero), fy(0)), 0.09, fill=METAL, color=METAL)
        say(c, fx(zero) + 0.12, fy(-6), str(round(zero)), pos="right", size="footnotesize")
        c.segment((10.4, fy(-22 - 11 * (-heat - 40) / 20)), (11.3, fy(-22 - 11 * (-heat - 40) / 20)), color=METAL, width=2.0, dash=dash)
        say(c, 11.45, fy(-22 - 11 * (-heat - 40) / 20), rf"$\Delta H = {heat}$", pos="right", size="footnotesize")
    say(c, 10.4, fy(40), bold("elimination"), pos="right", color=GIFT)
    say(c, 10.4, fy(30), "wins above zero", pos="right", size="footnotesize")
    say(c, 10.4, fy(8), bold("insertion"), pos="right", color=HYDROGEN)
    say(c, 10.4, fy(-2), "wins below zero", pos="right", size="footnotesize")


def step(c, o, k):
    """Frame k of the walk along hex-1-ene: 0, 2 and 4 are alkenes on a metal with hydrogen, 1 and 3 are alkyls."""
    double = {0: 1, 2: 2, 4: 3}.get(k)
    p = chain(c, o, 6, double, bond=0.44, start=30.0)
    for i in (0, 5):
        say(c, p[i][0] + (-0.14 if i == 0 else 0.14), p[i][1] - 0.02, str(i + 1), size="footnotesize", color="mutedtext")
    if double:
        a, b = p[double - 1], p[double]
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        q = (mid[0], o[1] + 1.15)
        c.segment(q, (mid[0], mid[1] + 0.12), color=SHORE, width=1.2, dash="dashed")
        c.segment(q, (q[0] + 0.6, q[1] + 0.12), color=CARBON, width=1.4)
        metal(c, q, r=0.27)
        ball(c, (q[0] + 0.62, q[1] + 0.13), "H", HYDROGEN, 0.17)
    else:
        a = p[(k + 1) // 2]
        q = (a[0], o[1] + 1.15)
        c.segment(q, a, color=CARBON, width=1.6)
        metal(c, q, r=0.27)


@figure("i3-08-metal-walks", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="Five frames of a chain of six carbon atoms. The double line stands at the end, then the metal sits on the second atom, then the double line lies between the second "
            "and the third, then the metal sits on the third, then the double line lies in the middle.")
def walks(c):
    page(c, FULL, 3.0)
    for k, (x, y) in enumerate(((2.2, 5.0), (6.75, 5.0), (11.3, 5.0), (4.5, 1.3), (9.05, 1.3))):
        panel(c, x - 1.95, y - 0.95, x + 1.95, y + 2.3, fill="white" if k % 2 else SOFT)
        say(c, x - 1.65, y + 1.95, bold(str(k + 1)))
        step(c, (x, y), k)
        say(c, x, y - 0.65, ("hex-1-ene", "metal on carbon 2", "hex-2-ene", "metal on carbon 3", "hex-3-ene")[k], size="footnotesize", color="mutedtext")
        if k in (0, 1, 3):
            c.arrow((x + 2.0, y + 0.7), (x + 2.55, y + 0.7), width=1.4)


@figure("i3-08-mixture-at-the-end", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Five bars with the drawings of five hexenes. Hex-1-ene one percent, Z-hex-2-ene 15, E-hex-2-ene 51, Z-hex-3-ene 7 and E-hex-3-ene 26 percent.")
def bars(c):
    page(c, FULL, 2.9)
    low, h = 2.35, 0.084
    for v in (20, 40):
        c.segment((1.1, low + h * v), (13.3, low + h * v), color="light", width=0.6)
        say(c, 1.0, low + h * v, rf"{v}\,\%", pos="left", size="footnotesize")
    c.segment((1.1, low), (13.3, low), width=1.0)
    for k, (name, share) in enumerate(zip(("hex-1-ene", r"(\emph{Z})-hex-2-ene", r"(\emph{E})-hex-2-ene", r"(\emph{Z})-hex-3-ene", r"(\emph{E})-hex-3-ene"), mixture(), strict=True)):
        x, v = 2.3 + 2.45 * k, 100 * share
        c.rounded_rect(x - 0.6, low, x + 0.6, low + h * v, 0.01, color=METAL, width=1.0, fill=tint(GIFT, 0.65 if k in (2, 4) else 0.85))
        say(c, x, low + h * v + 0.27, bold(rf"{v:.0f}\,\%"))
        double, z = ((1, False), (2, True), (2, False), (3, True), (3, False))[k]
        chain(c, (x, 1.35), 6, double, z, bond=0.4, turn={1: 30.0, 3: 0.0}.get(k, 0.0))
        say(c, x, 0.35, name, size="footnotesize")


@figure("i3-08-check-where-it-stops", size=(FULL, 1.65), aspect="auto", kind="structure",
        alt="Four metal alkyls. A has a methyl group, B a propyl group, C a carbon atom with three methyl groups behind the first one, D a propyl group and no empty place.")
def stops(c):
    page(c, FULL, 1.65)
    y = 1.75
    for k in range(4):
        x = 0.7 + 3.35 * k
        say(c, x - 0.3, 3.75, bold("ABCD"[k]), size="large")
        m = (x + 0.3, y)
        if k == 0:
            c.segment(m, (x + 1.3, y), color=CARBON, width=1.7)
            say(c, x + 1.65, y, r"$\mathrm{CH_3}$")
        elif k == 2:
            p = (x + 1.2, y + 0.42), (x + 1.95, y)
            c.path([m, *p], color="ink", width=1.7)
            for q in ((2.7, 0.42), (1.95, -0.85), (2.55, -0.5)):
                c.segment(p[1], (x + q[0], y + q[1]), color="ink", width=1.7)
        else:
            c.path([m, (x + 1.1, y + 0.42), (x + 1.85, y), (x + 2.6, y + 0.42)], color="ink", width=1.7)
        if k == 3:
            c.segment(m, (m[0], y + 1.15), color=CARBON, width=1.6)
            say(c, m[0], y + 1.38, r"$\mathrm{CO}$")
        else:
            c.rounded_rect(m[0] - 0.45, y + 0.72, m[0] + 0.45, y + 1.2, 0.2, color=EMPTY, width=1.2, dash="dashed")
            say(c, m[0], y + 0.96, "empty", color=EMPTY, size="footnotesize")
        metal(c, m, r=0.32)
        say(c, x + 1.25, 0.3, ("", "", "", "full, 18")[k], size="footnotesize", color="mutedtext")


@figure("i3-08-heavy-hydrogen-scrambles", size=(FULL, 2.1), aspect="auto", kind="mechanism",
        alt="Two chains of six carbon atoms. In the upper one a heavy hydrogen atom sits on the second carbon atom only. In the lower one heavy hydrogen is found on each "
            "carbon atom of the chain, a little on each.")
def scrambles(c):
    page(c, FULL, 2.1)
    for k, (y, head, words) in enumerate(((3.75, "one visit", "the mark stays where it went in"), (1.25, "a long walk", "a little of the mark on each"))):
        say(c, 0.2, y + 0.22, bold(head), pos="right")
        say(c, 0.2, y - 0.26, words, pos="right", size="footnotesize", color="mutedtext")
        p = chain(c, (9.4, y), 6, None, bond=1.15, width=1.8)
        for i, q in enumerate(p):
            up = 0.42 if i % 2 else -0.42
            if k == 0 and i != 1:
                continue
            c.circle((q[0], q[1] + up), 0.25, fill=tint(OTHER, 0.55 if k == 0 else 0.88), color=OTHER, width=1.3 if k == 0 else 0.9, dash="solid" if k == 0 else "dashed")
            say(c, q[0], q[1] + up, r"$\mathrm{^{2}H}$", size="footnotesize")
        for i in (0, 5):
            say(c, p[i][0] + (-0.25 if i == 0 else 0.25), p[i][1], str(i + 1), size="footnotesize", color="mutedtext")
