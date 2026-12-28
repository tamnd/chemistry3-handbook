"""I3, Chapter 14: one bond and three endings, in time, energy and light. fig:cbl-ways, fig:cbl-three-numbers, fig:cbl-slide, fig:cbl-water-gas,
fig:cbl-cork, fig:cbl-light, fig:cbl-check-way."""

import math

from _i3 import CARBON, DISC, EDGE, EMPTY, HYDROGEN, METAL, NITROGEN, SHORE, bold, ce, curl, page, panel, say
from _i3_01 import table
from _i3_12 import axes
from _i3_14 import ENZYME, HOT, THIN, VACUUM, WATER, YEAR, cobalt, colour, field, half_life, photon

from chb.figlib import FULL, figure, tint


def electrons(c, x, y, n=2, gap=0.1):
    for k in range(n):
        c.circle((x + (k - (n - 1) / 2) * 2 * gap, y), 0.06, fill=HOT, color=HOT, width=0.5)


def one(c, p, q, bulge, width):
    """A bent arrow with half a head, for one electron. The barb stands on the outer side."""
    curl(c, p, q, bulge, HOT, width, head=False)
    d = math.dist(p, q)
    top = ((p[0] + q[0]) / 2 - 2 * bulge * (q[1] - p[1]) / d, (p[1] + q[1]) / 2 + 2 * bulge * (q[0] - p[0]) / d)
    way = math.atan2(q[1] - top[1], q[0] - top[0]) + math.copysign(math.radians(145), bulge)
    c.segment(q, (q[0] + 0.2 * math.cos(way), q[1] + 0.2 * math.sin(way)), color=HOT, width=width + 0.2)


def bare(c, x, y, metal, s=0.8):
    """Cobalt in its ring with the base below and nothing above."""
    cobalt(c, x, y, None, True, metal, s)


@figure("i3-14-in-halves-or-to-one-side", size=(FULL, 2.95), aspect="auto", kind="mechanism",
        alt="Three rows. On the left cobalt with a flat ring and a methyl group above, with two electrons between them. First row: one half arrow and one electron go to each side, and cobalt +2 and a methyl "
            "radical are left. Second row: both electrons go to cobalt, which becomes +1, and the methyl group joins a partner. Third row: both go with the methyl group, and cobalt stays +3.")
def ways(c):
    page(c, FULL, 2.95)
    rows = (("in halves", "one electron for each", "Co^II", "CH3", "a radical"), ("to one side", "the pair stays with the metal", "Co^I", "CH3", "goes to a partner"),
            ("to one side", "the pair goes with carbon", "Co^III", "CH3^-", "keeps the pair"))
    for k, (name, words, after, group, what) in enumerate(rows):
        y = 6.1 - 2.35 * k
        x = 1.35
        cobalt(c, x, y, "CH3", True, "Co^III", 0.88, bond=SHORE)
        mid = y + 0.5
        electrons(c, x, mid, 2, 0.12)
        low, up = (x + 0.55, y + 0.12), (x + 0.55, y + 0.85)
        if k == 0:
            one(c, (x + 0.22, mid - 0.02), low, 0.16, 1.1)
            one(c, (x + 0.22, mid + 0.02), up, -0.16, 1.1)
        elif k == 1:
            curl(c, (x + 0.22, mid - 0.02), low, 0.16, HOT, 1.1)
        else:
            curl(c, (x + 0.22, mid + 0.02), up, -0.16, HOT, 1.1)
        c.arrow((3.0, y), (4.2, y), color="ink", width=1.4)
        bare(c, 5.75, y, after, 0.88)
        if k == 0:
            electrons(c, 5.75, y + 0.5, 1)
        elif k == 1:
            electrons(c, 5.75, y + 0.5, 2)
        say(c, 7.05, y + 0.1, "$+$")
        field(c, 7.95, y + 0.1, group, w=0.45)
        if k == 0:
            electrons(c, 7.95, y - 0.35, 1)
        elif k == 1:
            c.segment((8.4, y + 0.1), (8.85, y + 0.1), color=METAL, width=1.8)
            c.circle((9.08, y + 0.1), 0.24, fill=tint(NITROGEN, 0.7), color=NITROGEN, width=1.0)
        else:
            electrons(c, 7.95, y - 0.35, 2)
        say(c, 9.65, y + 0.42, bold(name), pos="right", size="small")
        say(c, 9.65, y + 0.0, words, pos="right", size="footnotesize")
        say(c, 9.65, y - 0.4, "a methyl radical" if k == 0 else "the methyl group " + what, pos="right", size="footnotesize", color="mutedtext")
        if k < 2:
            c.segment((0.1, y - 1.15), (13.36, y - 1.15), color="light", width=0.8)


@figure("i3-14-three-oxidation-numbers", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A table with four rows. Before the break cobalt +3, six d electrons, count 18. In halves +2, seven, 17 with the base and 15 without. The pair to the metal +1, eight, 18 and 16. The "
            "pair to carbon +3, six, 16 and 14.")
def three(c):
    page(c, FULL, 1.75)
    rows = [("ending", "cobalt", "d electrons", "count with base", "without base")]
    for name, number, ligands in (("before the break", 3, 1), ("in halves", 2, 0), ("the pair stays with the metal", 1, 0), ("the pair goes with carbon", 3, 0)):
        d = 9 - number
        whole = d + 8 + 2 + 2 * ligands                                 # the ring as an anion 8, the base 2, the methyl group as an anion 2
        rows.append((name, f"$+{number}$", str(d), str(whole), str(whole - 2)))
    table(c, 0.1, 4.0, (4.5, 1.6, 2.2, 2.6, 2.35), rows, h=0.72, tone={1: tint(SHORE, 0.88)})


@figure("i3-14-slide-the-strength", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A straight line on a graph of half-life at 37 degrees, in powers of ten of a second, against the strength from 60 to 180 kilojoules for each mole. At 67 the half-life is 0.02 seconds, "
            "at 131 it is 39 years, at 172 more than a hundred million years.")
def slide(c):
    page(c, FULL, 2.75)
    ticks = (-3, 0, 3, 6, 9, 12, 15)
    fx, fy = axes(c, (1.5, 1.2, 10.9, 6.2), (60, 180), (-3.6, 17.5), (60, 80, 100, 120, 140, 160, 180), ticks, "strength of the bond in kJ/mol", "half-life in seconds",
                  yl=[f"$10^{{{v}}}$" if v else "$1$" for v in ticks])
    f = lambda e: math.log10(half_life(e))
    for words, t in (("an hour", 3600), ("a year", YEAR), ("a million years", 1e6 * YEAR)):
        c.segment((fx(60), fy(math.log10(t))), (fx(180), fy(math.log10(t))), color=EMPTY, width=0.9, dash="dashed")
        say(c, fx(180) + 0.12, fy(math.log10(t)), words, pos="right", size="footnotesize", color=EMPTY)
    c.segment((fx(60), fy(f(60))), (fx(180), fy(f(180))), color=METAL, width=2.2)
    for e, words in ((ENZYME, "in the enzyme, at most 67"), (WATER, "in water, 131"), (VACUUM, "in the gas, 172")):
        p = (fx(e), fy(f(e)))
        c.circle(p, 0.1, fill=HOT, color=HOT, width=0.8)
        if e == VACUUM:
            say(c, p[0] - 0.2, p[1] + 0.12, words, pos="left", size="footnotesize")
        else:
            say(c, p[0] + 0.2, p[1] - 0.18, words, pos="right", size="footnotesize")


@figure("i3-14-water-gas-enzyme", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Three bars for the energy to break the bond. In the gas, without the base, 172 kilojoules for each mole. In water 131. In the enzyme less than 67, with a thin mark at 17 for a "
            "computed value.")
def places(c):
    page(c, FULL, 1.75)
    fx, _ = axes(c, (4.0, 1.05, 12.9, 4.2), (0, 190), (0, 1), (0, 50, 100, 150), (), "energy to part the two halves, in kJ/mol", "")
    for k, (name, more, e) in enumerate((("in the gas", "without the base", VACUUM), ("in water", "the whole molecule", WATER), ("in an enzyme", "upper limit", ENZYME))):
        y = 3.75 - 0.95 * k
        say(c, 3.85, y + 0.17, name, pos="left", size="small")
        say(c, 3.85, y - 0.2, more, pos="left", size="footnotesize", color="mutedtext")
        if k < 2:
            c.rounded_rect(fx(0), y - 0.25, fx(e), y + 0.25, 0.02, fill=tint(HOT, 0.55), color=HOT, width=1.0)
            say(c, fx(e) + 0.15, y, str(e), pos="right")
        else:
            c.rounded_rect(fx(0), y - 0.25, fx(e), y + 0.25, 0.02, fill=tint(HOT, 0.88), color=HOT, width=1.0, dash="dashed")
            c.arrow((fx(e) - 0.05, y), (fx(e) - 1.0, y), color=HOT, width=1.4)
            say(c, fx(e) + 0.15, y, "less than 67", pos="right")
            c.segment((fx(THIN), y - 0.32), (fx(THIN), y + 0.32), color="ink", width=1.0)
            say(c, fx(THIN) + 0.08, y + 0.47, "17, computed", pos="right", size="footnotesize")


def solvent(c, places_, r=0.24):
    for p in places_:
        c.circle(p, r, fill="#EEF2F7", color="#C3CCD8", width=0.8)


@figure("i3-14-cork-in-a-bottle", size=(FULL, 2.15), aspect="auto", kind="mechanism",
        alt="Three pictures. In the open the radical of carbon moves away from the cobalt between small round solvent molecules. In a narrow pocket with walls it stays beside the cobalt, and an "
            "arrow with two heads says that they can join again. In a pocket with a guest the radical takes a hydrogen atom from the guest.")
def cork(c):
    page(c, FULL, 2.15)
    titles = ("in the open: they part", "in a pocket: they join again", "in a pocket: a guest")
    for k, name in enumerate(titles):
        x0 = 0.05 + 4.52 * k
        panel(c, x0, 0.1, x0 + 4.32, 5.35)
        say(c, x0 + 2.16, 5.0, name, size="small")
        x, y = x0 + 1.55, 1.75
        if k == 0:
            solvent(c, [(x0 + 0.5, 3.4), (x0 + 0.55, 2.75), (x0 + 0.95, 4.05), (x0 + 2.1, 2.75), (x0 + 1.75, 3.35), (x0 + 1.15, 2.75), (x0 + 2.75, 2.45), (x0 + 3.35, 2.85),
                        (x0 + 3.85, 2.35), (x0 + 3.3, 1.6), (x0 + 3.9, 1.2), (x0 + 3.15, 0.75), (x0 + 1.6, 4.35)])
            cobalt(c, x, y, None, True, "Co^II", 0.9)
            c.arrow((x + 0.2, y + 0.5), (x0 + 2.85, 3.65), color=HOT, width=1.3)
            field(c, x0 + 3.35, 4.0, "CH2R", w=0.5, h=0.25, size="footnotesize")
            electrons(c, x0 + 3.35, 3.58, 1)
        else:
            wall = [(x0 + 0.15, 2.2), (x0 + 0.3, 3.4), (x0 + 0.9, 4.45), (x0 + 1.8, 4.6), (x0 + 2.2, 4.6)]
            right = [(x0 + 2.75, 4.4), (x0 + 3.0, 3.4), (x0 + 2.95, 2.2)] if k == 1 else [(x0 + 3.6, 4.5), (x0 + 4.15, 3.6), (x0 + 4.15, 2.2)]
            pts = [(x0 + 0.13, 2.2), *wall[1:], *right]
            c.polygon(pts, fill="#F8FAFC", color=None, width=0)
            c.path(pts, color="#8AA0BC", width=5.0)
            cobalt(c, x, y, None, True, "Co^II", 0.9)
            field(c, x + (0 if k == 1 else 0.15), 3.35, "CH2R", w=0.5, h=0.25, size="footnotesize")
            electrons(c, x + (0 if k == 1 else 0.15), 2.93, 1)
            if k == 1:
                c.arrow((x + 0.72, 2.7), (x + 0.72, 3.45), color=HOT, width=1.3)
                c.arrow((x + 0.72, 2.7), (x + 0.72, 2.0), color=HOT, width=1.3)
            else:
                gx = x0 + 3.4
                c.segment((gx, 2.65), (gx - 0.45, 3.3), color=HYDROGEN, width=1.6)
                c.rounded_rect(gx - 0.55, 2.2, gx + 0.55, 2.8, 0.15, fill=tint(EMPTY, 0.75), color=EMPTY, width=1.0)
                say(c, gx, 2.5, "guest", size="footnotesize")
                c.circle((gx - 0.45, 3.35), 0.2, fill=tint(HYDROGEN, 0.6), color=HYDROGEN, width=1.0)
                say(c, gx - 0.45, 3.35, "H", size="footnotesize")
                curl(c, (gx - 0.55, 3.62), (x + 0.6, 3.72), 0.2, HOT, 1.3)


@figure("i3-14-light-breaks-it", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A mole of photons carries 315 kilojoules at 380 nanometres and 160 at 750, a falling curve above bands of colour. A straight line at 131, the strength of the bond in water, lies "
            "below the whole curve. Two marks: violet light of 400 nanometres with 299 and green light of 520 nanometres with 230.")
def light(c):
    page(c, FULL, 2.45)
    fx, fy = axes(c, (1.5, 1.2, 11.3, 5.6), (380, 750), (0, 340), (400, 450, 500, 550, 600, 650, 700, 750), (0, 100, 200, 300), "wavelength in nm", "energy of a mole of photons in kJ")
    for k in range(74):
        a, b = 380 + 5 * k, 385 + 5 * k
        c.polygon([(fx(a), fy(0)), (fx(b) + 0.01, fy(0)), (fx(b) + 0.01, fy(photon(b))), (fx(a), fy(photon(a)))], fill=tint(colour(a + 2.5), 0.45), color=None, width=0)
    c.path([(fx(v), fy(photon(v))) for v in range(380, 751, 5)], color="ink", width=1.8)
    c.segment((fx(380), fy(WATER)), (fx(750), fy(WATER)), color=HOT, width=2.0)
    say(c, fx(750) + 0.12, fy(WATER), "131, the bond", pos="right", size="footnotesize", color=HOT)
    say(c, fx(750) + 0.12, fy(WATER) - 0.4, "in water", pos="right", size="footnotesize", color=HOT)
    for v in (400, 520):
        p = (fx(v), fy(photon(v)))
        c.circle(p, 0.1, fill="white", color="ink", width=1.4)
        say(c, p[0] + 0.18, p[1] + 0.22, f"{v} nm: {photon(v):.0f}", pos="right", size="footnotesize")


@figure("i3-14-check-which-way", size=(FULL, 2.05), aspect="auto", kind="mechanism",
        alt="Three breaks A, B and C of a bond between a metal +3 and a methyl group. In A one half arrow goes to each partner, and a methyl radical is left. In B the arrow goes to the metal, and "
            "a methyl group with an empty cloud is left. In C the arrow goes to carbon, and a methyl group with a pair is left. The number of the metal afterwards is a question mark.")
def which(c):
    page(c, FULL, 2.05)
    for k, (group, words) in enumerate((("CH3", "a radical"), ("CH3^+", "with an empty cloud"), ("CH3^-", "with a pair"))):
        x0 = 0.05 + 4.52 * k
        panel(c, x0, 0.1, x0 + 4.32, 5.1)
        say(c, x0 + 0.35, 4.72, bold("ABC"[k]))
        a, b, y = x0 + 1.25, x0 + 3.0, 3.85
        c.segment((a, y), (b, y), color=SHORE, width=2.2)
        electrons(c, (a + b) / 2, y, 2, 0.1)
        c.circle((a, y), 0.38, fill=DISC, color=EDGE, width=1.2)
        say(c, a, y, ce("M^III"), size="small")
        field(c, b, y, "CH3", w=0.42)
        m = (a + b) / 2
        if k == 0:
            one(c, (m + 0.12, y + 0.16), (b - 0.2, y + 0.42), 0.18, 1.3)
            one(c, (m - 0.12, y - 0.16), (a + 0.25, y - 0.42), 0.18, 1.3)
        elif k == 1:
            curl(c, (m - 0.12, y - 0.16), (a + 0.25, y - 0.42), 0.18, HOT, 1.3)
        else:
            curl(c, (m + 0.12, y + 0.16), (b - 0.2, y + 0.42), 0.18, HOT, 1.3)
        c.arrow((x0 + 2.16, 2.95), (x0 + 2.16, 2.25), color="ink", width=1.3)
        c.circle((a, 1.55), 0.38, fill=DISC, color=EDGE, width=1.2)
        say(c, a, 1.55, ce("M") + "$^{?}$", size="small")
        field(c, b, 1.55, group, w=0.45)
        if k != 1:
            electrons(c, b, 1.13, 1 if k == 0 else 2)
        say(c, x0 + 2.16, 0.5, "methyl, " + words, size="footnotesize", color=CARBON)
