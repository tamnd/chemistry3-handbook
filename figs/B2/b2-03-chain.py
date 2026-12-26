"""B2, Chapter 3: the chain of phosphates, the four reasons, the bonds that break and are made, and the wrong picture."""

import math

from _b2_03 import (
    FULL,
    GIBBS,
    GREY,
    HEAT,
    INK,
    METAL,
    NARROW,
    PHOSPHATE,
    RIGHT,
    WATER,
    WRONG,
    adp,
    atom,
    atp,
    bent,
    bond,
    card,
    chain,
    cross,
    drop,
    figure,
    hook,
    minus,
    page,
    phosphate,
    rect,
    tint,
    words,
)


def broken(c, x, y, r=0.22, ink=HEAT):
    """A crack in a bond."""
    c.path([(x - 0.3 * r, y + r), (x + 0.3 * r, y + 0.3 * r), (x - 0.3 * r, y - 0.3 * r), (x + 0.3 * r, y - r)], color=ink, width=1.6)


@figure("b2-03-opening-bond-riddle", size=(FULL, 2.4), kind="drawing",
        alt="Two open books. The first says that breaking a bond costs energy, and an arrow beside its bond points up. The second says that ATP gives energy when its bond "
            "breaks, and an arrow beside its bond points down. A question mark stands between the books.")
def riddle(c):
    page(c, FULL, 2.4)
    for x, a, b, up in ((3.2, "Breaking a bond", "costs energy.", True), (10.25, "ATP: the bond breaks", "and gives energy.", False)):
        c.rounded_rect(x - 2.9, 0.4, x + 2.9, 5.6, 0.15, fill="#FFFDF5", color=GREY, width=1.2)
        for k in range(3):
            c.segment((x - 2.9 + 0.12 * (k + 1), 0.4 - 0.09 * (k + 1)), (x + 2.9, 0.4 - 0.09 * (k + 1)), color=GREY, width=0.6)
        words(c, x, 5.05, a)
        words(c, x, 4.55, b)
        y = 2.35
        if up:
            bond(c, (x - 1.7, y), (x - 0.3, y), width=1.6)
            atom(c, x - 1.7, y, "C")
            atom(c, x - 0.3, y, "O")
            broken(c, x - 1.0, y)
        else:
            for k in range(3):
                c.circle((x - 2.1 + 0.85 * k, y), 0.3, fill=tint(PHOSPHATE, 0.6), color=PHOSPHATE, width=1.1)
                words(c, x - 2.1 + 0.85 * k, y, "P", PHOSPHATE)
            for k in range(2):
                c.segment((x - 1.8 + 0.85 * k, y), (x - 1.55 + 0.85 * k, y), color=INK, width=1.6)
            broken(c, x - 0.82, y)
        c.arrow((x + 1.4, 1.3 if up else 3.6), (x + 1.4, 3.6 if up else 1.3), color=HEAT if up else GIBBS, width=2.6)
        words(c, x + 1.6, 2.45, "up" if up else "down", HEAT if up else GIBBS, pos="right")
    words(c, 6.73, 3.0, "?", WRONG, size="Large")


@figure("b2-03-three-views-atp", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. What you see: a small dish with a white powder. What the particles are: a chain of three phosphates with four minus signs at a grey piece, and "
            "molecules of water around it. What one writes: ATP and water to ADP, phosphate and a proton, and an arrow down of 30.5 kilojoules for one mole.")
def views(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("what you see", "what the particles are", "what one writes")):
        x0 = 0.12 + 4.43 * k
        card(c, x0, 0.15, x0 + 4.3, 5.95)
        words(c, x0 + 2.15, 6.4, name)
    x = 2.27
    pts = [(x + 1.25 * math.cos(math.pi * k / 30), 2.6 + 0.75 * math.sin(math.pi * k / 30) + 0.05 * math.sin(7 * k)) for k in range(31)]
    c.polygon(pts, fill="#F3F4F6", color=GREY, width=0.9)
    c.path([(x - 1.75, 2.95), (x - 1.45, 2.2), (x + 1.45, 2.2), (x + 1.75, 2.95)], color=INK, width=1.4)
    c.segment((x - 1.5, 2.6), (x + 1.5, 2.6), color=GREY, width=0.7)
    words(c, x, 1.4, "a white powder")
    x, y = 5.1, 3.2
    c.rounded_rect(4.75, y - 0.45, 5.75, y + 0.45, 0.2, fill=tint(GREY, 0.8), color=GREY, width=1.0)
    for k in range(3):
        u = 6.08 + 0.68 * k
        c.circle((u, y), 0.33, fill=tint(PHOSPHATE, 0.6), color=PHOSPHATE, width=1.0)
        for s in ((0,) if k < 2 else (-1, 1)):
            minus(c, u + 0.02, y + 0.13 * s)
    for u, v, t in ((5.2, 4.3, -90), (6.1, 4.2, -80), (6.9, 4.3, -100), (7.75, 4.15, -140), (8.3, 3.4, 180), (8.2, 2.55, 160), (7.4, 2.15, 100), (6.5, 2.2, 90), (5.5, 2.1, 80),
                    (4.9, 5.1, 10), (7.4, 5.2, 200), (6.2, 5.1, 60), (5.0, 1.1, 40), (6.7, 1.0, 130), (8.1, 1.2, 100)):
        drop(c, u, v, t, 0.13)
    x = 9.13
    words(c, x + 2.0, 5.3, r"$\mathrm{ATP^{4-} + H_2O \to}$")
    words(c, x + 2.0, 4.75, r"$\mathrm{ADP^{3-} + HPO_4^{2-} + H^+}$")
    c.segment((x + 0.25, 3.7), (x + 1.7, 3.7), color=INK, width=1.8)
    c.segment((x + 0.85, 1.2), (x + 2.6, 1.2), color=INK, width=1.8)
    c.arrow((x + 1.25, 3.65), (x + 1.25, 1.27), color=GIBBS, width=2.2)
    words(c, x + 1.5, 2.65, "30.5 kJ/mol", GIBBS, pos="right")
    atp(c, x + 0.65, 3.98, 0.2, "")
    drop(c, x + 1.35, 3.95, 60, 0.12)
    adp(c, x + 1.65, 0.75, 0.2, "")
    phosphate(c, x + 2.3, 0.75, 0.09, "")


@figure("b2-03-break-and-make-again", size=(FULL, 2.8), kind="energy-profile",
        alt="Three levels. From ATP and water two arrows go up: break one P-O bond, break one O-H bond. From the top two arrows of about the same length go down: make one P-O "
            "bond, make one O-H bond. The end, ADP and phosphate, lies a little lower than the start, by 30.5 kilojoules for one mole.")
def books_of_bonds(c):
    page(c, FULL, 2.8)
    low, top, end, half = 1.95, 6.1, 1.05, 4.35
    c.segment((0.3, low), (4.3, low), color=INK, width=2.0)
    c.segment((4.0, top), (9.4, top), color=INK, width=1.4, dash="dashed")
    c.segment((9.1, end), (13.1, end), color=INK, width=2.0)
    words(c, 6.7, top + 0.32, "the pieces, thought apart", GREY)
    words(c, 1.6, low - 0.35, "ATP and water")
    words(c, 11.2, end - 0.4, "ADP, phosphate and H⁺")
    for x, ink, ends, said in ((3.6, HEAT, ((low, half), (half, top)), "break"), (9.75, RIGHT, ((top, half - 0.25), (half - 0.25, end)), "make")):
        for (a, b), kind in zip(ends, (("P", "O"), ("O", "H")), strict=True):
            c.arrow((x, a), (x, b), color=ink, width=2.0)
            m = (a + b) / 2
            left = said == "break"
            u = x - 1.35 if left else x + 1.2
            bond(c, (u, m), (u + 0.8, m), width=1.4)
            atom(c, u, m, kind[0])
            atom(c, u + 0.8, m, kind[1])
            if left:
                broken(c, u + 0.4, m)
                words(c, u - 0.3, m, said, ink, pos="left")
            else:
                words(c, u + 1.1, m, said, ink, pos="right")
    c.segment((4.3, low), (8.9, low), color=GREY, width=0.7, dash="dashed")
    c.segment((6.9, end), (9.1, end), color=GREY, width=0.7, dash="dashed")
    c.arrow((7.4, low), (7.4, end), color=GIBBS, width=2.4)
    words(c, 7.2, (low + end) / 2, r"$-$30.5 kJ/mol", GIBBS, pos="left")


@figure("b2-03-four-charges", size=(FULL, 2.5), kind="structure",
        alt="The chain of ATP: adenosine, then three phosphorus atoms with an oxygen atom between each two. Each has a double-bonded oxygen above and an oxygen with a minus sign "
            "below, and the last one has one more minus sign at its end. A magnesium ion with two plus signs lies below, between oxygen atoms of the last two phosphates.")
def charges(c):
    page(c, FULL, 2.5)
    at = chain(c, 3.4, 3.6, 2.7, 1.05)
    m = ((at["D2"][0] + at["D3"][0]) / 2, 1.05)
    for n in ("D2", "D3"):
        bond(c, at[n], m, colour=METAL, width=1.3, a=0.3, b=0.5, dash="dashed")
    c.circle(m, 0.45, fill=tint(METAL, 0.65), color=METAL, width=1.2)
    words(c, *m, r"$\mathrm{Mg^{2+}}$")
    words(c, 0.4, 0.9, "four minus signs on the chain", HEAT, pos="right")


def ion(c, x, y, double, v=0.74):
    """One drawing of the ion of phosphate with one hydrogen. double is the oxygen with the double bond: U, R or D."""
    at = {"H": (x - 1.35, y), "L": (x - v, y), "U": (x, y + v), "R": (x + v, y), "D": (x, y - v)}
    for n in "LURD":
        bond(c, (x, y), at[n], 2 if n == double else 1)
    bond(c, at["L"], at["H"], a=0.18, b=0.18)
    atom(c, x, y, "P")
    for n in "LURD":
        atom(c, *at[n], "O")
        if n not in ("L", double):
            minus(c, at[n][0] + 0.26, at[n][1] + (0.17 if n != "D" else -0.13))
    atom(c, *at["H"], "H", r=0.17)


@figure("b2-03-phosphate-shares", size=(FULL, 2.3), kind="structure",
        alt="Left: three drawings of the phosphate ion with one hydrogen, and arrows with two heads between them. The double bond stands at another oxygen each time, and the two "
            "minus signs at the other two. Right: one oxygen between two phosphorus atoms, with an arrow from it to each side.")
def shares(c):
    page(c, FULL, 2.3)
    for k, d in enumerate("URD"):
        ion(c, 1.65 + 3.0 * k, 3.1, d)
        if k:
            c.arrow((3.0 * k - 0.3, 4.35), (3.0 * k + 0.25, 4.35), color=INK, both=True)
    words(c, 4.65, 1.35, "one ion, three drawings", GREY)
    c.segment((9.35, 0.7), (9.35, 5.3), color=tint(GREY, 0.5), width=0.8)
    p, o, q = (10.15, 3.1), (11.4, 3.1), (12.65, 3.1)
    for a, s in ((p, 1), (q, 1)):
        for v in (0.74, -0.74):
            bond(c, a, (a[0], a[1] + v), 2 if v > 0 else 1)
            atom(c, a[0], a[1] + v, "O")
            if v < 0:
                minus(c, a[0] + 0.26, a[1] + v - 0.13)
        bond(c, a, o)
        bond(c, a, (a[0] + (0.62 if a is q else -0.62), a[1]), b=0.0)
        atom(c, *a, "P")
    atom(c, *o, "O")
    bent(c, (11.28, 3.4), (10.45, 3.42), -0.32)
    bent(c, (11.52, 3.4), (12.35, 3.42), 0.32)
    words(c, 11.4, 1.35, "one oxygen, two that draw", GREY)
    words(c, 11.4, 4.75, "the link", PHOSPHATE)


def shell(c, balls, r, far=0.36, step=0.5, free=None):
    """One layer of water around a row of balls of radius r. free(u, v) says where no water may stand."""
    seen = []
    n = 720
    for x, y in balls:
        for k in range(n):
            t = 2 * math.pi * k / n
            u, v = x + (r + far) * math.cos(t), y + (r + far) * math.sin(t)
            if min(math.dist((u, v), b) for b in balls) > r + far - 1e-6 and not (free and free(u, v)):
                seen.append((u, v, math.degrees(t) + 180))
    seen.sort(key=lambda p: math.atan2(p[1] - balls[0][1], p[0] - sum(b[0] for b in balls) / len(balls)))
    put = []
    for u, v, t in seen:
        if all(math.dist((u, v), q[:2]) > step for q in put):
            put.append((u, v, t))
    for u, v, t in put:
        drop(c, u, v, t, 0.13)
    return len(put)


def phosphates(c, x, y, signs, r=0.4, word=True):
    """A row of phosphates as balls that touch, each with its minus signs, and the rest of the molecule at the left."""
    if word:
        c.rounded_rect(x - 1.35, y - 0.42, x - 0.33, y + 0.42, 0.2, fill=tint(GREY, 0.82), color=GREY, width=1.0)
    balls = [(x + 1.9 * r * k, y) for k in range(len(signs))]
    for (u, v), n in zip(balls, signs, strict=True):
        c.circle((u, v), r, fill=tint(PHOSPHATE, 0.62), color=PHOSPHATE, width=1.1)
        for s in ((0,) if n == 1 else (-1, 1)):
            minus(c, u + 0.02, v + 0.15 * s)
    return balls


@figure("b2-03-water-around", size=(FULL, 2.4), kind="particles",
        alt="Left, before: a row of three phosphates with four minus signs and one layer of water molecules around it, their hydrogen atoms towards the ions. Right, after: a row "
            "of two phosphates with three minus signs and a single phosphate with two, each with a layer of water of its own.")
def around(c):
    page(c, FULL, 2.4)
    y = 2.9
    a = shell(c, phosphates(c, 2.3, y, (1, 1, 2)), 0.4, free=lambda u, v: u < 1.95)
    b = shell(c, phosphates(c, 8.0, y, (1, 2)), 0.4, free=lambda u, v: u < 7.65)
    b += shell(c, phosphates(c, 11.6, y, (2,), word=False), 0.4)
    assert b > a
    c.arrow((4.95, y), (6.0, y), color=INK, width=1.6)
    words(c, 2.6, 5.4, "before: one shell")
    words(c, 9.8, 5.4, "after: two shells")
    words(c, 2.6, 0.6, "ATP", PHOSPHATE)
    words(c, 8.2, 0.6, "ADP", PHOSPHATE)
    words(c, 11.6, 0.6, r"$\mathrm{HPO_4^{2-}}$", PHOSPHATE)


@figure("b2-03-check-which-reason", size=(NARROW, 2.5), kind="drawing",
        alt="Three invented books. Book 1: ATP has four minus signs on one short chain; after the split they sit on two ions. Book 2: in ATP one oxygen serves two phosphorus atoms; "
            "afterwards each phosphate has its own. Book 3: the last bond of ATP is full of energy; when it breaks, the energy comes out.")
def reasons(c):
    page(c, NARROW, 2.5)
    said = (("ATP has four minus signs on one short chain.", "After the split they sit on two ions."),
            ("In ATP one oxygen atom serves two phosphorus atoms.", "Afterwards each phosphate has its own."),
            ("The last bond of ATP is full of energy.", "When it breaks, the energy comes out."))
    for k, lines in enumerate(said):
        y = 5.3 - 2.05 * k
        card(c, 0.15, y - 0.85, 11.95, y + 0.85, fill="#FFFDF5")
        rect(c, 0.45, y - 0.55, 1.75, y + 0.55, tint((RIGHT, WATER, HEAT)[k], 0.75), GREY, 0.9)
        c.segment((0.62, y - 0.55), (0.62, y + 0.55), color=GREY, width=0.8)
        words(c, 1.2, y, str(k + 1))
        for j, w in enumerate(lines):
            words(c, 2.15, y + 0.27 - 0.54 * j, w, pos="right")


@figure("b2-03-error-energy-in-the-bond", size=(FULL, 2.8), kind="structure",
        alt="Left, with a cross: a chain of three phosphates, a crack in the last link and a yellow star with the word energy. Right, with a hook: ATP and water on a high level, "
            "ADP and phosphate with water around them on a low one. Beside the arrow: one P-O and one O-H break, one P-O and one O-H are made.")
def wrong(c):
    page(c, FULL, 2.8)
    card(c, 0.15, 0.2, 5.0, 6.9, WRONG)
    card(c, 5.3, 0.2, 13.3, 6.9, RIGHT)
    cross(c, 0.6, 6.45)
    hook(c, 5.75, 6.4)
    words(c, 1.0, 6.43, "one line of the drawing", WRONG, pos="right")
    words(c, 6.15, 6.43, "all bonds, and the water", RIGHT, pos="right")
    star = [(3.05 + r * math.cos(math.pi * k / 9), 4.35 + 0.72 * r * math.sin(math.pi * k / 9)) for k in range(18) for r in ((1.25 if k % 2 else 0.85),)]
    c.polygon(star, fill="#FDE68A", color="#D97706", width=1.1)
    words(c, 3.05, 4.35, "energy!", WRONG)
    for k in range(3):
        u = 1.15 + 1.25 * k
        c.circle((u, 2.5), 0.36, fill=tint(PHOSPHATE, 0.6), color=PHOSPHATE, width=1.1)
        words(c, u, 2.5, "P", PHOSPHATE)
        if k:
            c.segment((u - 0.89, 2.5), (u - 0.36, 2.5), color=INK, width=1.8)
    broken(c, 3.02, 2.5, 0.3)
    x = 5.6
    c.segment((x, 4.55), (x + 3.0, 4.55), color=INK, width=2.0)
    c.segment((x + 2.2, 1.55), (x + 5.6, 1.55), color=INK, width=2.0)
    atp(c, x + 0.75, 5.0, 0.32, "")
    drop(c, x + 2.0, 5.05, 60, 0.17)
    words(c, x + 1.5, 4.2, "ATP and water")
    adp(c, x + 3.05, 2.15, 0.32, "")
    phosphate(c, x + 4.75, 2.15, 0.13, "")
    for u, v, t in ((2.45, 2.35, -10), (3.05, 2.85, -90), (3.65, 2.35, 190), (4.3, 2.2, 0), (4.75, 2.65, -90), (5.2, 2.2, 180)):
        drop(c, x + u, v, t, 0.12)
    words(c, x + 3.9, 1.1, "ADP, phosphate, their water")
    c.arrow((x + 2.6, 4.5), (x + 2.6, 3.05), color=GIBBS, width=2.4)
    for k, (w, ink) in enumerate((("break: P\u2013O and O\u2013H", HEAT), ("make: P\u2013O and O\u2013H", RIGHT), ("then charges, sharing,", INK), ("water, H⁺", INK))):
        words(c, x + 3.35, 5.75 - 0.5 * k, w, ink, pos="right")


@figure("b2-03-problem-change-one-atom", size=(FULL, 3.1), kind="structure",
        alt="Above: the chain of ATP with an oxygen atom between each two of its three phosphorus atoms. Below: the same chain, and between the last two phosphorus atoms stands a "
            "CH2 group in the place of the oxygen atom. All the other atoms are the same.")
def one_atom(c):
    page(c, FULL, 3.1)
    chain(c, 3.4, 5.85, 2.6, 0.85, names=False)
    chain(c, 3.4, 2.05, 2.6, 0.85, link=r"$\mathrm{CH_2}$", names=False)
