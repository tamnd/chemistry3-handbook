"""B1, Chapter 2: the weak holds. Five forces on one page, one scale of energies, a row of hooks, five places to name, and the card."""
import math

import numpy as np
from _b1 import MINUS, OILY, PLUS, STRUT, WATER, badge, page, tint
from _b1_02 import CUT, RADIUS, bar, bond, disc, dots, hydrogens, rotated, sticks, water, write
from _b1_numbers import COULOMB, HYDROGEN_BOND, OILY_SURFACE, WATER_PERMITTIVITY, thermal
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

COLOURS = "real"
GREY, WET = "#6B7280", "#2B78B0"
RT = thermal()
METHANE = hydrogens([(0, 0, 0)], [[]])


def words(c, p, t, color="mutedtext", pos="center", gap=0, **kw):
    c.text(p, t if t.startswith("$") else STRUT + t, pos=pos, color=color, gap=gap, **kw)


def frame(c, x, y, w, h, title):
    c.rounded_rect(x, y, x + w, y + h, 0.12, color="muted", width=0.7)
    words(c, (x + w / 2, y + h - 0.32), title, "ink")


def measure(c, x0, x1, y, t, up=0.0):
    """A line with two feet for a distance, and feelers up to the atoms."""
    for x in (x0, x1):
        c.segment((x, y - 0.1), (x, y + 0.1 + up), color="muted", width=0.7)
    c.segment((x0, y), (x1, y), color="muted", width=0.9)
    words(c, ((x0 + x1) / 2, y - 0.32), t)


def ammonium():
    """CH3NH3+ with one N-H along +x, the N at the origin."""
    atoms, pairs = hydrogens([(0, 0, 0), (-0.149, 0, 0)], [[1], [0]])
    atoms[0] = ("N", atoms[0][1])
    return rotated(atoms, 69), pairs


def acetate():
    """CH3COO- with one O at the origin, the rest to the right of it."""
    h = math.radians(63)
    c1 = np.array([0.126 * math.cos(h), -0.126 * math.sin(h), 0])
    o2, c2 = c1 + 0.126 * np.array([-math.cos(h), -math.sin(h), 0]), c1 + np.array([0.152, 0, 0])
    atoms, pairs = hydrogens([tuple(c1), tuple(c2)], [[1], [0]])
    keep = [i for i in range(len(atoms)) if i < 2 or (1, i) in pairs]
    out = [atoms[i] for i in keep] + [("O", (0, 0, 0)), ("O", tuple(o2))]
    n = len(out)
    return out, [(0, 1)] + [(1, k) for k in range(2, n - 2)] + [(0, n - 2), (0, n - 1)]


@figure("b1-02-five-forces-one-page", size=(FULL, 3.5), kind="structure",
        alt="Five frames. Contact: two argon atoms that touch, 0.38 nm from middle to middle. Hydrogen bond: two molecules of water with a broken "
            "line from a hydrogen to the other oxygen, 0.29 nm between the oxygens. Charge and dipole: a ball with a plus and the oxygen of a molecule "
            "of water, 0.30 nm. Two charges: a small molecule with a positive end, NH3, and one with a negative end, COO, 0.30 nm between N and O. "
            "Oil in water: two molecules of methane touch, 0.40 nm from middle to middle, with fifteen molecules of water around them and no line.")
def five(c):
    page(c, FULL, 3.5)
    s, w, h, top = 4.9, 4.32, 4.15, 4.55                     # cm for 1 nm, the frames
    # contact
    x, y = 0.05, top
    frame(c, x, y, w, h, "contact")
    a, b, m = x + w / 2 - 0.19 * s, x + w / 2 + 0.19 * s, y + 2.35
    for u in (a, b):
        c.circle((u, m), RADIUS["Ar"] * s, fill=tint(GREY, 0.8), color=GREY, width=0.9)
        c.label((u, m), r"\mathrm{Ar}", pos="center")
    measure(c, a, b, y + 0.95, "0.38 nm", 0.35)
    # hydrogen bond
    x = 0.05 + w + 0.2
    frame(c, x, y, w, h, "hydrogen bond")
    a = x + w / 2 - 0.29 * s / 2 - 0.05
    b = a + 0.29 * s
    k = 0.56
    dots(c, (a + 0.096 * s, m), (b, m), GREY, 1.6, (k * 0.11 * s, k * RADIUS["O"] * s))
    water(c, a, m, s, 52.25, k)
    water(c, b, m, s, -57, k)
    measure(c, a, b, y + 0.95, "0.29 nm", 0.35)
    # charge and dipole
    x = 0.05 + 2 * (w + 0.2)
    frame(c, x, y, w, h, "charge and dipole")
    a = x + w / 2 - 0.15 * s - 0.15
    b = a + 0.30 * s
    dots(c, (a, m), (b, m), GREY, 1.6, (0.5, k * RADIUS["O"] * s))
    badge(c, "plus", a, m, 0.48)
    water(c, b, m, s, 0, k)
    measure(c, a, b, y + 0.95, "0.30 nm", 0.35)
    # two charges
    x, y, m = 0.05, 0.1, 0.1 + 2.4
    frame(c, x, y, w, h, "two charges")
    a = x + w / 2 - 0.15 * s - 0.3
    b = a + 0.30 * s
    dots(c, (a + 0.109 * s, m), (b, m), GREY, 1.6, (k * 0.11 * s, 0.42 * RADIUS["O"] * s))
    sticks(c, *ammonium(), a, m, s, k=0.5)
    sticks(c, *acetate(), b, m, s, k=0.5)
    badge(c, "plus", a - 0.25, m + 0.72, 0.18)
    badge(c, "minus", b + 0.2, m + 0.72, 0.18)
    measure(c, a, b, y + 0.68, "0.30 nm", 0.2)
    # oil in water
    x, wide = 0.05 + w + 0.2, 2 * w + 0.2
    frame(c, x, y, wide, h, "oil in water")
    m, mid, s = y + 1.95, x + wide / 2, 3.6                  # smaller than the other frames
    a, b = mid - 0.2 * s, mid + 0.2 * s
    for u, turn in ((a, 20), (b, 75)):
        c.circle((u, m), 0.2 * s, fill=tint(OILY, 0.82), color=OILY, width=0.8)
        sticks(c, *METHANE, u, m, s, turn=turn, tilt=20, k=0.45)
    around = [(-0.58, 0.02, 100), (-0.47, 0.28, 200), (-0.2, 0.34, -35), (0.10, 0.345, 205), (0.38, 0.32, -20), (0.585, 0.12, 120),
              (0.56, -0.18, 60), (0.30, -0.34, 10), (0.02, -0.35, 160), (-0.26, -0.34, 20), (-0.52, -0.26, 160), (-0.88, 0.2, 250), (-0.86, -0.18, 30),
              (0.86, 0.29, 200), (0.90, -0.06, 280)]
    for u, v, turn in around:
        water(c, mid + u * s, m + v * s, s, turn, 0.6)


ROWS = (("contact, two argon atoms", 1.2, None, OILY), ("hydrogen bond", *HYDROGEN_BOND, WET), ("charge and one water", 59, None, "#7C3AED"),
        ("two charges, 0.3 nm apart", COULOMB / WATER_PERMITTIVITY / 3, COULOMB / 1.9 / 3, MINUS), ("oily surface, 0.3 to 1 nm²", 3.1, -OILY_SURFACE, OILY),
        ("C-C bond", 350, None, "#111827"))


@figure("b1-02-field-weak-forces", size=(FULL, 2.95), kind="graph",
        alt="A scale of energy with steps of ten from 1 to 1000 kJ/mol. A grey line stands at 2.5. A dot for the contact of two argon atoms lies at "
            "1.2, left of the line. A bar for the hydrogen bond runs from 6 to 30, a dot for a charge and one water lies at 59, a bar for two charges "
            "runs from 6 to 244, and a bar for oily surface from 3 to 10. The dot of the C-C bond lies far to the right at 350.")
def field(c):
    page(c, FULL, 2.95)
    x0, y0, w, h = 4.9, 1.2, 8.2, 5.4

    def at(e):
        return x0 + w * math.log10(e) / 3
    for d in range(3):
        for k in range(1, 10):
            c.segment((at(k * 10 ** d), y0), (at(k * 10 ** d), y0 + h), color="light", width=0.9 if k == 1 else 0.35, layer=BACK)
    c.segment((at(1000), y0), (at(1000), y0 + h), color="light", width=0.9, layer=BACK)
    c.segment((x0, y0), (x0 + w, y0), color="ink", width=1.0)
    for e in (1, 10, 100, 1000):
        c.text((at(e), y0), str(e), pos="below", gap=4)
    words(c, (x0 + w / 2, y0 - 0.8), "energy, kJ/mol")
    c.segment((at(RT), y0), (at(RT), y0 + h), color=GREY, width=2.4)
    words(c, (at(RT), y0 + h + 0.25), "$RT$, the heat", GREY)
    assert round(COULOMB / WATER_PERMITTIVITY / 3, 1) == 5.9 and round(COULOMB / 1.9 / 3) == 244
    for i, (name, a, b, colour) in enumerate(ROWS):
        y = y0 + h - 0.6 - i * 0.85
        words(c, (x0 - 0.2, y), name, "ink", "left")
        if b:
            bar(c, at(a), y - 0.16, at(b) - at(a), 0.32, colour, tint(colour, 0.55), 1.0)
        else:
            c.circle((at(a), y), 0.14, n=30, fill=colour, color=colour)


@figure("b1-02-velcro-of-many", size=(FULL, 2.5), kind="drawing",
        alt="Left, two plates that are held together by a single thick link, with the chance 10 to the minus 61 below. Right, two plates with a row "
            "of one hundred thin links between them. Eight of them are open. Below stands 10 to the minus 109.")
def velcro(c):
    page(c, FULL, 2.5)
    y0, y1 = 2.75, 4.35
    ratio = math.exp(6 / RT)
    p = 1 / (1 + ratio)
    assert round(100 * math.log10(p)) == -109 and round(-350 / RT / math.log(10)) == -61 and round(1 / p) == 12
    for x, w in ((0.5, 2.6), (4.3, 9.0)):
        bar(c, x, y0 - 0.42, w, 0.42, GREY, tint(GREY, 0.72), 0.8)
        bar(c, x, y1, w, 0.42, GREY, tint(GREY, 0.72), 0.8)
    c.segment((1.8, y0), (1.8, y1), color="#111827", width=6)
    shut = np.random.default_rng(1).random(100) >= p
    n = int(100 - shut.sum())
    assert n == 8, n
    for k in range(100):
        x = 4.3 + 9.0 * (k + 0.5) / 100
        if shut[k]:
            c.segment((x, y0), (x, y1), color=OILY, width=1.1)
        else:
            c.segment((x, y0), (x, y0 + 0.5), color=MINUS, width=1.1)
            c.segment((x, y1), (x, y1 - 0.5), color=MINUS, width=1.1)
    words(c, (1.8, y1 + 0.8), "one hold of 350 kJ/mol", "ink")
    words(c, (8.8, y1 + 0.8), "a hundred hooks of 6 kJ/mol", "ink")
    for x, t in ((1.8, "10^{-61}"), (8.8, "10^{-109}")):
        c.label((x, 1.1), t, pos="center")
        words(c, (x, 1.75), "all open at once")
    words(c, (8.8, 0.42), "8 of them are open at this moment", MINUS)


@figure("b1-02-check-find-the-forces", size=(0.9 * FULL, 3.4), kind="structure",
        alt="Two large molecules as grey areas on the left and on the right, with groups that point at each other in the water between them. A: two "
            "groups that end in CH3. B: a C=O on the left and an H-N on the right, with a broken line. C: COO minus on the left, NH3 plus on the "
            "right. D: an NH3 plus on the right and the oxygen of a molecule of water. E: an OH on the left and the oxygen of a molecule of water, with a broken line.")
def find(c):
    page(c, 0.9 * FULL, 3.4)
    w, h, left, right = 0.9 * 2.54 * FULL, 8.6, 3.1, 8.9
    t = np.linspace(0, 1, 60)
    for x, s in ((left, 1), (right, -1)):
        side = [(x + 0.18 * math.sin(9 * u + (0 if s > 0 else 2)), 0.1 + (h - 0.2) * u) for u in t]
        edge = 0.1 if s > 0 else w - 0.1
        c.polygon([(edge, 0.1), *side, (edge, h - 0.1)], fill=tint(GREY, 0.88), color=None, layer=BACK)
        c.path(side, color=GREY, width=1.2)
    ys = dict(zip("ABCDE", (7.6, 6.0, 4.4, 2.8, 1.2)))
    for k, y in ys.items():
        c.text((0.75, y), k, pos="center", color="ink")
    y = ys["A"]                                             # two branched ends
    for s, x in ((1, left), (-1, right)):
        q = (x + s * 1.35, y)
        bond(c, (x, y), q, color=OILY, width=1.3)
        for v in (0.42, -0.42):
            e = (q[0] + s * 0.62, y + v)
            bond(c, q, e, cut=(0, CUT), color=OILY, width=1.3)
            write(c, e, "CH3", s < 0, OILY)
    y = ys["B"]
    bond(c, (left, y), (left + 1.2, y), cut=(0, CUT))
    write(c, (left + 1.2, y), "C", False)
    bond(c, (left + 1.2, y), (left + 2.1, y), 2, (CUT, CUT))
    write(c, (left + 2.1, y), "O", False)
    bond(c, (left + 1.2, y), (left + 0.75, y - 0.62), cut=(CUT, 0))
    bond(c, (right, y), (right - 1.2, y), cut=(0, CUT))
    write(c, (right - 1.2, y), "N", False)
    bond(c, (right - 1.2, y), (right - 2.0, y), cut=(CUT, CUT))
    write(c, (right - 2.0, y), "H", False)
    bond(c, (right - 1.2, y), (right - 0.75, y - 0.62), cut=(CUT, 0))
    dots(c, (left + 2.1, y), (right - 2.0, y), GREY, 1.6, (0.22, 0.22))
    y = ys["C"]
    bond(c, (left, y), (left + 1.2, y), cut=(0, CUT), color=MINUS)
    write(c, (left + 1.2, y), "COO-", False, MINUS)
    bond(c, (right, y), (right - 1.1, y), cut=(0, CUT), color=PLUS)
    write(c, (right - 1.1, y), "NH3+", True, PLUS)
    y = ys["D"]
    bond(c, (right, y), (right - 1.1, y), cut=(0, CUT), color=PLUS)
    write(c, (right - 1.1, y), "NH3+", True, PLUS)
    water(c, right - 3.0, y, 5.2, 180, 0.72)
    y = ys["E"]
    bond(c, (left, y), (left + 1.1, y), cut=(0, CUT))
    write(c, (left + 1.1, y), "O", False)
    bond(c, (left + 1.1, y), (left + 1.85, y), cut=(CUT, CUT))
    write(c, (left + 1.85, y), "H", False)
    dots(c, (left + 1.85, y), (left + 3.15, y), GREY, 1.6, (0.22, 0.57))
    water(c, left + 3.15, y, 5.2, 0, 0.72)


@figure("b1-02-summary-forces-in-water", size=(FULL, 3.0), kind="drawing",
        alt="A card with five rows and four columns: the hold, how strong, how far, and in water. Contact: about 1 kJ/mol for two atoms, short, "
            "nearly the same. Hydrogen bond: 6 to 30, short and with a direction, a trade. Charge and dipole: tens, longer, the coat of a charge. "
            "Two charges: 116 at a permittivity of 4, long, 20 times weaker. Oily surface: 10 for 1 nm², short, only there in water.")
def card(c):
    page(c, FULL, 3.0)
    xs, top, step = (0.95, 4.15, 7.55, 10.15), 6.95, 1.12
    for x, t in zip(xs, ("the hold", "how strong, kJ/mol", "how far", "what water does")):
        words(c, (x, top), t, pos="right")
    c.segment((0.1, top - 0.38), (13.36, top - 0.38), color="ink", width=1.0)
    rows = (("contact", "about 1 for two atoms", "short", "changes little"),
            ("hydrogen bond", "6 to 30", "short, one way", "makes it a trade"),
            ("charge and dipole", "tens", "longer", "is the dipole itself"),
            ("two charges", "116 at permittivity 4", "long", "20 times weaker"),
            ("oil in water", "10 for each nm²", "one water wide", "is the cause"))
    for i, row in enumerate(rows):
        y = top - 0.95 - i * step
        for x, t in zip(xs, row):
            words(c, (x, y), t, "ink", "right")
        if i < 4:
            c.segment((0.1, y - step / 2), (13.36, y - step / 2), color="light", width=0.7)
        u = 0.45
        if i == 0:
            for s in (-1, 1):
                c.circle((u + 0.15 * s, y), 0.15, n=30, fill=tint(GREY, 0.7), color=GREY, width=0.7)
        elif i == 1:
            c.circle((u - 0.22, y), 0.12, n=30, fill="#F4F4F5", color="ink", width=0.7)
            c.circle((u + 0.24, y), 0.12, n=30, fill="#D9534F", color="ink", width=0.7)
            c.segment((u - 0.08, y), (u + 0.1, y), color=GREY, width=1.2, dash="dashed")
        elif i == 2:
            badge(c, "plus", u - 0.2, y, 0.17)
            disc(c, (u + 0.22, y), "O", 0.13)
        elif i == 3:
            badge(c, "plus", u - 0.19, y, 0.17)
            badge(c, "minus", u + 0.19, y, 0.17)
        else:
            bar(c, u - 0.36, y - 0.25, 0.72, 0.5, WATER, tint(WATER, 0.75), 0.7)
            for s in (-1, 1):
                c.circle((u + 0.13 * s, y), 0.13, n=30, fill=tint(OILY, 0.5), color=OILY, width=0.7)
    assert round(WATER_PERMITTIVITY / 4) == 20
