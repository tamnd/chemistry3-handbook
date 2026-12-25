"""I2, Chapter 11, Section 4: six arms round one ion. fig:che-edta-closes, fig:che-edta-row, fig:che-check-water, fig:che-edta-hydrogens,
fig:che-soap, and fig:che-check-count of Section 2, which has the same claw."""

import math

from _i2 import STRUT, page
from _i2_02 import molecule, put
from _i2_11 import ENN, POWER, ROWS
from _i2_11_draw import ACID, EDGE, SHORE, WATER_HUE, arrow, dot, panel, seat

from chb.figlib import FULL, figure, tint

HANDS = {0: ENN, 1: ENN, 2: ACID, 3: ACID, 4: ACID, 5: ACID}          # seats 0 and 1 are nitrogen, the others acid groups
CHAINS = ((0, 1), (0, 5), (0, 4), (1, 2), (1, 3))


def round_about(p, q, o, peak, n=24):
    """A curve from p to q that passes o at the distance peak."""
    mid = ((p[0] + q[0]) / 2 - o[0], (p[1] + q[1]) / 2 - o[1])
    d = math.hypot(*mid)
    u = (mid[0] / d, mid[1] / d)
    top = (o[0] + u[0] * (2 * peak - d), o[1] + u[1] * (2 * peak - d))
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * top[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * top[1] + t * t * q[1])
            for t in (k / n for k in range(n + 1))]


def claw(c, x, y, r, held, word="M", metal=True):
    """EDTA flat round a metal. held holds the seats that are taken by a hand; at the other seats a water molecule still sits."""
    at = {k: seat(x, y, r if k in held else 1.8 * r, k) for k in range(6)}
    for a, b in CHAINS:
        far = max(math.dist(at[a], (x, y)), math.dist(at[b], (x, y))) / r
        both = a in held and b in held
        peak = (1.5 if abs(a - b) in (2, 4) else 1.27) if both else 1.42 if far > 1.5 and (b - a) % 6 in (2, 4) else None
        if peak is None:
            c.segment(at[a], at[b], color=ENN, width=1.6)
        else:
            c.path(round_about(at[a], at[b], (x, y), peak * r), color=ENN, width=1.6)
    for k in range(6):
        p = seat(x, y, r, k)
        c.segment(seat(x, y, 0.42 * r, k), p, color=HANDS[k] if k in held else WATER_HUE, width=1.0, dash="solid" if k in held else "dotted")
        if k not in held:
            dot(c, p, WATER_HUE, 0.13 * r, True)
        dot(c, at[k], HANDS[k], 0.17 * r)
    c.circle((x, y), 0.42 * r, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label((x, y), rf"\mathrm{{{word}}}", pos="center", gap=0, size="footnotesize", tick=True)


@figure("i2-11-edta-closes-in-frames", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Six frames. A metal ion with six places. In the first frame one hand of EDTA holds and five water molecules sit at the metal. In each frame one "
            "more hand holds and one more water molecule goes free. In the sixth all six hands hold and six water molecules are free.")
def closes(c):
    page(c, FULL, 3.4)
    order = (5, 0, 1, 2, 3, 4)
    for k in range(6):
        x0, y0 = 0.15 + 4.43 * (k % 3), 4.42 - 4.27 * (k // 3)
        panel(c, x0, y0, x0 + 4.28, y0 + 4.1)
        claw(c, x0 + 1.75, y0 + 2.3, 0.82, set(order[:k + 1]))
        for j in range(k + 1):
            dot(c, (x0 + 3.92, y0 + 3.7 - 0.42 * j), WATER_HUE, 0.12, True)
        c.text((x0 + 0.25, y0 + 0.35), STRUT + f"{k + 1} hand{'s' if k else ''}, {k + 1} water free", pos="right", gap=0)
        c.text((x0 + 0.3, y0 + 3.75), STRUT + rf"\textbf{{{k + 1}}}", gap=0)


ORDER = ("Mg2+", "Ca2+", "Sr2+", "Ba2+", "Mn2+", "Fe2+", "Co2+", "Ni2+", "Cu2+", "Zn2+", "Cd2+", "Fe3+")


@figure("i2-11-edta-row-of-metals", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Twelve bars in kJ/mol. Whole free energies: magnesium 60, calcium 71, strontium 60, barium 44, manganese 89, iron(II) 91, cobalt 104, nickel "
            "115, copper 117, zinc 103, cadmium 104, iron(III) 158. The freedom is the larger part in every bar. Only magnesium has a red piece of 14.")
def row(c):
    page(c, FULL, 3.3)
    x0, scale = 1.9, 0.0635
    for v in range(0, 161, 40):
        c.segment((x0 + scale * v, 0.95), (x0 + scale * v, 7.75), color="light", width=0.7)
        c.label((x0 + scale * v, 0.8), str(v), pos="below", gap=1, size="footnotesize", tick=True)
    seen = []
    for k, ion in enumerate(ORDER):
        power, heat = ROWS[(ion, "EDTA", 1, "minteq")]
        whole, y = POWER * power, 7.45 - 0.565 * k
        free = whole + heat
        c.label((1.7, y), rf"\mathrm{{{ion[:-2]}^{{{ion[-2:]}}}}}", pos="left", gap=0)
        bar = lambda a, b, hue, k, dash="solid": c.rounded_rect(x0 + scale * a, y - 0.2, x0 + scale * b, y + 0.2, 0.01, fill=tint(hue, k), color=hue, width=0.8, dash=dash)
        bar(0, min(whole, free), "#0E7490", 0.3)
        if heat < 0:
            bar(free, whole, "#C2410C", 0.72)
            assert free > whole / 2
        else:
            bar(whole, free, "#BE123C", 0.3)
            assert abs(whole - 60.3) < 0.05 and abs(free - 74.1) < 0.05
        c.label((x0 + scale * max(whole, free) + 0.12, y), f"{whole:.0f}", pos="right", gap=0, size="footnotesize", tick=True, halo=True)
        seen.append(round(whole))
    assert seen == [60, 71, 60, 44, 89, 91, 104, 115, 117, 103, 104, 158]
    for x, hue, k, word in ((6.95, "#0E7490", 0.3, "freedom"), (9.15, "#C2410C", 0.72, "heat"), (10.7, "#BE123C", 0.3, "heat against")):
        c.rounded_rect(x, 0.12, x + 0.38, 0.38, 0.01, fill=tint(hue, k), color=hue, width=0.8)
        c.text((x + 0.5, 0.25), STRUT + word, pos="right", gap=0, color=hue)
    c.text((x0, 0.25), STRUT + "free energy, kJ/mol", pos="right", gap=0)


@figure("i2-11-check-count-the-free", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left: a calcium ion with six water molecules and one EDTA with six hands. Right: a calcium ion held by all six hands of EDTA, and an empty "
            "box with a question mark for the water.")
def check(c):
    page(c, FULL, 2.0)
    panel(c, 0.15, 0.75, 6.3, 4.9)
    panel(c, 7.55, 0.75, 13.3, 4.9)
    for k in range(6):
        c.segment((1.6, 2.8), seat(1.6, 2.8, 1.05, k), color=WATER_HUE, width=1.0)
        dot(c, seat(1.6, 2.8, 1.05, k), WATER_HUE, 0.17, True)
    c.circle((1.6, 2.8), 0.44, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label((1.6, 2.8), r"\mathrm{Ca}", pos="center", gap=0, size="footnotesize", tick=True)
    loose(c, 4.65, 2.8, 1.0)
    arrow(c, 6.4, 7.45, 2.8)
    claw(c, 9.25, 2.8, 1.05, set(range(6)), word="Ca")
    c.rounded_rect(11.25, 1.7, 13.0, 3.9, 0.12, fill="white", color="mutedtext", width=1.0, dash="dashed")
    c.label((12.12, 3.15), r"\mathbf{?}", pos="center", gap=0)
    c.text((12.12, 2.25), STRUT + "water", gap=0, color=WATER_HUE)
    c.text((3.2, 0.35), STRUT + "before", gap=0, color="mutedtext")
    c.text((10.4, 0.35), STRUT + "after", gap=0, color="mutedtext")


def loose(c, x, y, s):
    """A free EDTA: two nitrogen hands in the middle, two acid groups on each side."""
    n1, n2 = (x - 0.4 * s, y), (x + 0.4 * s, y)
    c.segment(n1, n2, color=ENN, width=1.8)
    for u in (-1, 1):
        for v in (-1, 1):
            p = (x + 1.1 * u * s, y + 0.6 * v * s)
            c.segment(n1 if u < 0 else n2, p, color=ENN, width=1.8)
            dot(c, p, ACID, 0.17 * s)
    dot(c, n1, ENN, 0.17 * s)
    dot(c, n2, ENN, 0.17 * s)


@figure("i2-11-check-freed-water", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="Left: a nickel ion with six water molecules. Right: three ligands with their hands marked by discs. Ammonia has one, glycinate has two, "
            "nitrilotriacetate has four.")
def freed(c):
    from _i2_02 import discs
    page(c, FULL, 2.1)
    panel(c, 0.15, 0.2, 3.5, 5.1)
    for k in range(6):
        c.segment((1.82, 2.95), seat(1.82, 2.95, 1.2, k), color=WATER_HUE, width=1.0)
        dot(c, seat(1.82, 2.95, 1.2, k), WATER_HUE, 0.19, True)
    c.circle((1.82, 2.95), 0.5, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label((1.82, 2.95), r"\mathrm{Ni}", pos="center", gap=0, tick=True)
    c.text((1.82, 0.75), STRUT + "nickel, 6 water", gap=0, color="mutedtext")
    for x0, x1, name, hands, words, bond in ((3.75, 5.65, None, (), "ammonia", 0), (5.9, 8.95, "glycinate", (1, 5), "glycinate", 0.72),
                                             (9.2, 13.3, "nta", (), "nitrilotriacetate", 0.66)):
        panel(c, x0, 0.2, x1, 5.1)
        m = (x0 + x1) / 2
        c.text((m, 0.75), STRUT + words, gap=0, color="mutedtext")
        if name == "glycinate":
            d = put(c, molecule("glycinate"), (m, 2.95), bond=bond)
            discs(c, d, hands, 0.25)
        elif name is None:
            c.circle((m, 2.95), 0.42, fill=tint("#1D4ED8", 0.68), color=None)
            c.label((m, 2.95), r"\mathrm{NH_3}", pos="center", gap=0)
        else:
            nta(c, m, 2.95, bond)


def nta(c, x, y, b):
    """Nitrilotriacetate by hand: nitrogen in the middle, three arms with CH2 and a carboxylate group, one oxygen of each marked."""
    o = (x, y)
    c.circle(o, 0.25, fill=tint("#1D4ED8", 0.68), color=None)
    for a, bend in ((90, -1), (210, -1), (330, 1)):
        to = lambda p, w, f=1.0: (p[0] + f * b * math.cos(math.radians(w)), p[1] + f * b * math.sin(math.radians(w)))
        ch2 = to(o, a)
        c.segment(to(o, a, 0.36), ch2, color="ink", width=1.3)
        acid = to(ch2, a + 60 * bend)
        c.segment(ch2, acid, color="ink", width=1.3)
        single, double = to(acid, a), to(acid, a + 120 * bend)
        c.segment(acid, to(acid, a, 0.66), color="ink", width=1.3)
        w = math.radians(a + 120 * bend + 90)
        for g in (-0.045, 0.045):
            p, q = acid, to(acid, a + 120 * bend, 0.68)
            c.segment((p[0] + g * math.cos(w), p[1] + g * math.sin(w)), (q[0] + g * math.cos(w), q[1] + g * math.sin(w)), color="ink", width=1.1)
        c.circle(single, 0.25, fill=tint("#BE123C", 0.7), color=None)
        c.label(single, r"\mathrm{O^{-}}", pos="center", gap=0)
        c.label(double, r"\mathrm{O}", pos="center", gap=0)
    c.label(o, r"\mathrm{N}", pos="center", gap=0)


@figure("i2-11-edta-and-its-hydrogens", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Left: the acid EDTA with four OH groups. Right: the ion with four minus charges and no hydrogen at the acid groups. Two arrows between them: four "
            "hydrogen ions go when acid is taken away, and come back in sour water.")
def hydrogens(c):
    page(c, FULL, 2.15)
    for x, name, words in ((3.0, "edta", "the acid"), (10.5, "edta-4", "the ion of the tables")):
        put(c, molecule(name), (x, 3.0), bond=0.62)
        c.text((x, 0.4), STRUT + words, gap=0, color="mutedtext")
    c.arrow((6.05, 3.2), (7.4, 3.2), color="ink", width=1.5)
    c.arrow((7.4, 2.8), (6.05, 2.8), color="ink", width=1.5)
    c.label((6.72, 3.65), r"-\,4\,\mathrm{H^+}", pos="center", gap=0)
    c.label((6.72, 2.35), r"+\,4\,\mathrm{H^+}", pos="center", gap=0)
    c.text((6.72, 1.85), STRUT + "sour water", gap=0, color="mutedtext")


@figure("i2-11-soap-and-scale", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="Two glasses. Left: calcium and carbonate ions sit together in a crust on the floor. Right: each calcium ion is inside a claw, and the "
            "carbonate ions swim free.")
def scale(c):
    page(c, FULL, 2.0)
    for x0, words in ((0.15, "without a claw: a crust of calcium carbonate"), (6.85, "with a claw: calcium stays in the water")):
        panel(c, x0, 0.75, x0 + 6.45, 4.9)
        c.text((x0 + 3.22, 0.35), STRUT + words, gap=0)
    for j in range(2):
        for k in range(10):
            p = (0.75 + 0.58 * k, 1.1 + 0.52 * j)
            (calcium if (j + k) % 2 == 0 else carbonate)(c, p)
    for p in ((1.6, 4.1), (5.1, 3.3)):
        calcium(c, p)
        c.arrow((p[0], p[1] - 0.35), (p[0], p[1] - 1.0), color="mutedtext", width=1.0)
    for p in ((3.2, 3.6), (4.4, 4.4)):
        carbonate(c, p)
        c.arrow((p[0], p[1] - 0.35), (p[0], p[1] - 1.0), color="mutedtext", width=1.0)
    for x, y in ((8.2, 3.7), (10.2, 2.1), (12.0, 3.75)):
        claw(c, x, y, 0.62, set(range(6)), word="Ca")
    for p in ((8.0, 1.6), (9.95, 4.3), (12.3, 1.7), (11.75, 1.15), (7.4, 2.2)):
        carbonate(c, p)


def calcium(c, p):
    c.circle(p, 0.25, fill="#CBD5E1", color=EDGE, width=0.9)
    c.label(p, r"\mathrm{Ca}", pos="center", gap=0, size="scriptsize", tick=True)


def carbonate(c, p):
    for a in (90, 210, 330):
        q = (p[0] + 0.14 * math.cos(math.radians(a)), p[1] + 0.14 * math.sin(math.radians(a)))
        c.circle(q, 0.12, fill=tint("#BE123C", 0.45), color="#BE123C", width=0.7)
    c.circle(p, 0.08, fill="#334155", color=None)
    assert SHORE
