"""I1, Chapter 9, section 9.4: where the protons sit, phosphate over the pH, chains and rings, ATP, and a piece of DNA."""

import math

import numpy as np
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

from _i1_09 import (
    DOWN,
    FINE,
    MARK,
    NUMBER,
    PAPER,
    STICK,
    UP,
    P,
    box,
    ce,
    cross,
    flat,
    page,
    rect,
    say,
    tint,
)

COLOURS = "real"   # dark mode of the site keeps them

RED, BROWN = "#DC2626", "#B45309"
p_, o_, h_ = r"\mathrm{P}", r"\mathrm{O}", r"\mathrm{H}"


def acid(c, x, y, hands, size="Large", ring=True, k=1.0):
    """A phosphorus atom with a double bond to O above, and three hands: "OH", "H" or "O" for a bridge that goes on."""
    atoms, bonds = {"p": (x, y, p_), "o": (x, y + 1.15 * k, o_)}, [("p", "o", 2)]
    for i, (what, (dx, dy)) in enumerate(zip(hands, ((-1.15, 0), (0, -1.15), (1.15, 0)), strict=True)):
        dx, dy = dx * k, dy * k
        if what == "H":
            atoms[f"h{i}"] = (x + dx, y + dy, h_)
            bonds.append(("p", f"h{i}", 1))
            if ring:
                rect(c, x + dx - 0.3, y + dy - 0.3, x + dx + 0.3, y + dy + 0.3, color=STICK, width=1.2, fill="#ECEEF1")
        elif what:
            atoms[f"o{i}"] = (x + dx, y + dy, o_)
            bonds.append(("p", f"o{i}", 1))
            if what == "OH":
                q = (x + dx + (0.95 * k if dx > 0 else -0.95 * k), y + dy) if dx else (x + 0.95 * k, y + dy)
                atoms[f"h{i}"] = (*q, h_)
                bonds.append((f"o{i}", f"h{i}", 1))
                if ring:
                    c.circle(q, 0.32, fill=tint(RED, 0.18), color=RED, width=1.4)
    flat(c, atoms, bonds, size=size, back=0.27)
    return atoms


@figure("i1-09-acid-that-hides-a-proton", size=(FULL, 2.35), kind="structure",
        alt="Two formulas. Left, H3PO3: phosphorus with a double bond to one oxygen, two groups O-H, whose H are in red circles, and one H "
            "directly on phosphorus, in a grey square. Right, H3PO4: phosphorus with a double bond to one oxygen and three groups O-H, all "
            "three H in red circles.")
def hidden(c):
    page(c, FULL, 2.35)
    acid(c, 3.4, 3.4, ("OH", "OH", "H"))
    acid(c, 10.0, 3.4, ("OH", "OH", "OH"))
    c.label((0.55, 5.45), ce("H3PO3"), pos="right", gap=0, size="Large")
    c.label((7.15, 5.45), ce("H3PO4"), pos="right", gap=0, size="Large")
    c.circle((1.3, 0.55), 0.24, fill=tint(RED, 0.18), color=RED, width=1.4)
    c.text((1.7, 0.55), "can leave as a proton", pos="right", gap=0, size=FINE)
    rect(c, 7.2, 0.31, 7.68, 0.79, color=STICK, width=1.2, fill="#ECEEF1")
    c.text((7.85, 0.55), "stays", pos="right", gap=0, size=FINE)


PK = (2.15, 7.20, 12.35)


def parts(ph_):
    """The four shares, from three protons to none, in percent."""
    h, k = 10 ** -ph_, [10 ** -p for p in PK]
    t = [h ** 3, h * h * k[0], h * k[0] * k[1], k[0] * k[1] * k[2]]
    return [100 * v / sum(t) for v in t]


@figure("i1-09-phosphate-with-ph", size=(0.95 * FULL, 3.0), kind="graph",
        alt="Four curves of the share in percent over the pH from 0 to 14. H3PO4 falls near pH 2, H2PO4 minus leads from 2 to 7, HPO4 two "
            "minus from 7 to 12, PO4 three minus after 12. At pH 7.4 a dashed line meets the middle curves at 39 and 61 percent.")
def with_ph(c):
    page(c, 0.95 * FULL, 3.0)
    f = ph.Frame(c, (0, 14), (0, 100), box=(1.15, 1.0, 12.2, 6.35))
    f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=(0, 25, 50, 75, 100), over=0.25)
    c.label((1.4, 6.95), r"\text{share}\ (\%)", pos="right", gap=0, size=FINE)
    c.label((12.3, 0.25), r"\text{pH}", pos="center", gap=0, size=FINE)
    xs = np.linspace(0, 14, 281)
    looks = (("ink", "dotted", ce("H3PO4"), 0.75, 88, "right"), ("#2563EB", "solid", ce("H2PO4^-"), 4.7, 91, "center"),
             (BROWN, "solid", ce("HPO4^2-"), 9.8, 91, "center"), (MARK, "dashed", ce("PO4^3-"), 13.35, 91, "center"))
    for i, (colour, dash, name, x, y, pos) in enumerate(looks):
        c.path(f.pts(xs, [parts(x)[i] for x in xs]), color=colour, width=2.0, dash=dash)
        c.label(f(x, y), name, pos=pos, gap=0, color=colour, size="small", halo=True)
    a, b = parts(7.4)[1], parts(7.4)[2]
    c.segment(f(7.4, 0), f(7.4, b), color="muted", width=1.0, dash="dashed")
    for v, printed, colour, pos in ((a, 39, "#2563EB", "right"), (b, 61, BROWN, "right")):
        c.circle(f(7.4, v), 0.1, fill=colour, color="ink", width=0.6)
        c.label(f(7.4, v), say(v, printed), pos=pos, gap=6, color=colour, size="small", halo=True)
    c.label(f(7.4, 8), r"\text{blood, }7.4", pos="right", gap=4, size=FINE, halo=True)


def triangle(c, x, y, s, up=1, turn=None):
    """A unit from above, as on the paper of Chapter 8: three corners are oxygen atoms, the fourth is the dot in the middle."""
    r = s / math.sqrt(3)
    a0 = turn if turn is not None else (90 if up > 0 else -90)
    pts = [np.array([x + r * math.cos(math.radians(a0 + a)), y + r * math.sin(math.radians(a0 + a))]) for a in (0, 120, 240)]
    c.polygon(pts, fill=tint(P, 0.45), width=1.0)
    c.circle((x, y), 0.17, fill=P, color="ink", width=0.5)
    return pts


def oxygens(c, pts, r=0.15):
    seen = []
    for p in pts:
        if not any(np.linalg.norm(p - q) < 0.02 for q in seen):
            seen.append(p)
            c.circle(p, r, fill="#E11D2E", color="ink", width=0.5)
    return len(seen)


@figure("i1-09-chain-of-phosphates", size=(FULL, 2.55), kind="structure",
        alt="Four drawings of units, each a triangle of three red oxygen balls with an orange phosphorus ball in the middle, and one more "
            "oxygen that points to the reader. One unit PO4 with charge 3 minus; two that share a corner, P2O7 with 4 minus; three in a "
            "chain, P3O10 with 5 minus; three in a ring, P3O9 with 3 minus.")
def chains(c):
    page(c, FULL, 2.55)
    s, r = 1.25, 1.25 / math.sqrt(3)
    y = 3.6
    for x0, n, name, count in ((1.25, 1, "PO4^3-", 4), (3.6, 2, "P2O7^4-", 7), (6.75, 3, "P3O10^5-", 10)):
        pts = []
        for i in range(n):                              # the shared corners lie on one line, the triangles up and down in turn
            up = -1 if i % 2 else 1
            pts += triangle(c, x0 + s * i, y - 0.36 + up * r / 2, s, up)
        assert oxygens(c, pts) + n == count
        c.label((x0 + s * (n - 1) / 2, 0.85), ce(name), pos="center", gap=0)
    at = np.array([11.75, 3.5])
    pts = []
    d = r / 2 + s * math.sqrt(3) / 6
    for a in (90, 210, 330):
        m = at + d * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        pts += triangle(c, *m, s, turn=a)
    assert oxygens(c, pts) + 3 == 9
    c.label((11.75, 0.85), ce("P3O9^3-"), pos="center", gap=0)
    c.circle((0.3, 0.2), 0.12, fill="#E11D2E", color="ink", width=0.5)
    c.text((0.55, 0.2), "oxygen", pos="right", gap=0, size=FINE)
    c.circle((2.6, 0.2), 0.14, fill=P, color="ink", width=0.5)
    c.text((2.85, 0.2), "phosphorus, with one more oxygen toward you", pos="right", gap=0, size=FINE)


@figure("i1-09-cut-a-chain", size=(FULL, 3.0), kind="energy-profile",
        alt="Three levels on one scale. From H4P2O7 and H2O a long arrow goes up, 830, to pieces with free atoms. From there a slightly "
            "longer arrow goes down, 852, to two H3PO4. The gap between the first level and the last is 22.3, all in kJ/mol.")
def cut(c):
    page(c, FULL, 3.0)
    po, oh, q = 366.0, NUMBER["O-H"], -NUMBER["H4P2O7 + H2O"]
    up = po + oh
    assert abs(up - 830) < 1 and abs(up + q - 852) < 1
    low, k = 1.35, 0.0061
    top = low + k * up
    end = low - k * q
    c.segment((0.3, low), (4.0, low), width=2.0)
    c.segment((4.4, top), (9.0, top), width=2.0)
    c.segment((9.4, end), (13.1, end), width=2.0)
    c.path([(4.0, low), (12.0, low)], color="muted", width=0.7, dash="dashed")
    c.arrow((4.85, low), (4.85, top), color=UP, width=2.6)
    c.arrow((8.55, top), (8.55, end), color=DOWN, width=2.6)
    c.label((4.85, (low + top) / 2), say(up, 830, 0, 0.6), pos="right", gap=6, color=UP)
    c.label((8.55, (low + top) / 2), say(up + q, 852, 0, 0.6), pos="left", gap=6, color=DOWN)
    c.label((2.15, low), ce("H4P2O7") + r"+" + ce("H2O"), pos="above", gap=5)
    c.label((11.25, low), r"2\," + ce("H3PO4"), pos="above", gap=5)
    c.label((6.7, top), r"\text{one }\mathrm{P{-}O}\text{ and one }\mathrm{O{-}H}\text{ open}", pos="above", gap=5, size="small")
    c.label((11.25, end), say(q, 22.3, 1) + r"\text{ lower}", pos="below", gap=6, color=MARK, size="small")
    c.text((0.3, 0.3), "kJ/mol", pos="right", gap=0, size=FINE)


def balls(c, x, y, n, step=0.62, r=0.27):
    """The letters of ATP: a block for the sugar and its base, and n phosphates in a chain."""
    c.rounded_rect(x, y - 0.42, x + 1.35, y + 0.42, 0.1, fill="#E7E0F3", color="ink", width=0.9)
    c.label((x + 0.675, y), r"\mathrm{A}", pos="center", gap=0)
    for i in range(n):
        q = x + 1.35 + 0.45 + step * i
        c.segment((q - 0.45, y), (q, y), color=STICK, width=1.6)
    for i in range(n):
        q = x + 1.35 + 0.45 + step * i
        c.circle((q, y), r, fill=tint(P, 0.75), color="ink", width=0.7)
        c.label((q, y), p_, pos="center", gap=0, size=FINE)
    return x + 1.35 + 0.45 + step * (n - 1)


@figure("i1-09-atp-where-is-the-energy", size=(FULL, 2.7), kind="drawing",
        alt="A pair of scales that leans a little to the right. On the left pan a block A with three phosphates in a chain, and a water "
            "molecule. On the right pan a block A with two phosphates and one phosphate by itself, with more small water drops around them.")
def atp(c):
    page(c, FULL, 2.7)
    m = np.array([6.73, 5.6])
    t = math.radians(-4.0)
    arm = 3.6
    l, r = m - arm * np.array([math.cos(t), math.sin(t)]), m + arm * np.array([math.cos(t), math.sin(t)])
    c.polygon([(6.63, 0.55), (6.83, 0.55), (6.79, 5.6), (6.67, 5.6)], fill="#9AA3AD", width=0.8)
    c.polygon([(5.7, 0.3), (7.76, 0.3), (7.3, 0.6), (6.16, 0.6)], fill="#9AA3AD", width=0.8)
    c.segment(l, r, width=3.4, color="#6B7280")
    c.circle(m, 0.16, fill="#F5C518", width=0.8)
    pans = []
    for p in (l, r):
        y = p[1] - 3.3
        w = 2.95
        c.segment(p, (p[0] - w + 0.25, y), width=0.7, color="muted")
        c.segment(p, (p[0] + w - 0.25, y), width=0.7, color="muted")
        c.path([(p[0] - w, y), (p[0] - w + 0.45, y - 0.32), (p[0] + w - 0.45, y - 0.32), (p[0] + w, y)], closed=True, fill="#DDE2E8", width=0.9)
        pans.append(y)
    assert pans[1] < pans[0]
    end = balls(c, l[0] - 2.35, pans[0] + 0.72, 3)
    water(c, (end + 1.05, pans[0] + 0.72))
    x = r[0] - 2.5
    end = balls(c, x, pans[1] + 0.72, 2)
    lone = end + 1.25
    c.circle((lone, pans[1] + 0.72), 0.27, fill=tint(P, 0.75), color="ink", width=0.7)
    c.label((lone, pans[1] + 0.72), p_, pos="center", gap=0, size=FINE)
    for a in (0, 60, 120, 180):
        water(c, (lone + 0.68 * math.cos(math.radians(a)), pans[1] + 0.95 + 0.68 * math.sin(math.radians(a))), 0.5)
    for d in (-0.35, 0.35):
        water(c, (end - 0.3 + d, pans[1] + 1.35), 0.5)
    c.label((l[0], pans[0] - 0.75), r"\text{ATP and water}", pos="center", gap=0, size="small")
    c.label((r[0], pans[1] - 0.75), r"\text{ADP and phosphate}", pos="center", gap=0, size="small")


def water(c, at, k=1.0):
    x, y = at
    for q in (-1, 1):
        c.circle((x + q * 0.19 * k, y - 0.13 * k), 0.11 * k, fill="white", color="ink", width=0.5)
    c.circle((x, y), 0.19 * k, fill="#E11D2E", color="ink", width=0.5)


@figure("i1-09-misconception-stored-energy", size=(FULL, 2.3), kind="drawing",
        alt="Two pictures. Left, crossed out in red: scissors cut a pressed spring between two phosphates and yellow rays fly out. Right: "
            "a step up and then a longer step down, so that the end lies lower than the start.")
def stored(c):
    page(c, FULL, 2.3)
    box(c, 0.1, 0.1, 6.55, 5.74)
    box(c, 6.9, 0.1, 13.36, 5.74)
    y = 2.9
    for a in range(20, 341, 40):
        t = math.radians(a)
        if abs(math.sin(t)) > 0.35:
            c.arrow((3.32 + 1.0 * math.cos(t), y + 1.0 * math.sin(t)), (3.32 + 1.95 * math.cos(t), y + 1.95 * math.sin(t)), color="#D97706", width=2.2)
    ph.spring(c, (1.75, y), (4.9, y), coils=9, width=0.75)
    for x in (1.45, 5.2):
        c.circle((x, y), 0.5, fill=tint(P, 0.75), width=0.9)
        c.label((x, y), p_, pos="center", gap=0)
    cross(c, 0.4, 0.4, 6.25, 5.44)
    a, top, b = 2.0, 4.75, 1.05
    assert top - b > top - a > 0
    c.segment((7.2, a), (9.0, a), width=2.2)
    c.segment((9.2, top), (11.1, top), width=2.2)
    c.segment((11.3, b), (13.1, b), width=2.2)
    c.arrow((9.1, a), (9.1, top), color=UP, width=3.0)
    c.arrow((11.2, top), (11.2, b), color=DOWN, width=3.0)
    c.text((8.0, 3.55), "bonds open", pos="center", gap=0, size=FINE, color=UP)
    c.text((12.35, 3.3), "new bonds", pos="center", gap=0, size=FINE, color=DOWN)
    c.path([(9.0, a), (13.1, a)], color="muted", width=0.7, dash="dashed")
    c.arrow((12.7, a), (12.7, b), color=MARK, width=1.6)
    c.text((12.55, (a + b) / 2), "the rest", pos="left", gap=0, size=FINE, color=MARK)


@figure("i1-09-dna-backbone", size=(0.95 * FULL, 2.6), kind="structure",
        alt="A strand from left to right: a sugar, drawn as a ring of five, a phosphate, a sugar, a phosphate and a sugar. Each phosphate has "
            "one P with four O: two in the chain, one with a double bond, and one with a minus sign. From each sugar a letter hangs down.")
def dna(c):
    page(c, 0.95 * FULL, 2.6)
    y = 4.05
    sugars = (1.55, 6.35, 11.15)
    for i, x in enumerate(sugars):
        pts = [(x + 0.8 * math.cos(math.radians(90 + 72 * k)), y + 0.72 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
        c.polygon(pts, fill="#EFE7D2", width=1.1)
        c.text((x, y - 0.02), "sugar", pos="center", gap=0, size=FINE)
        c.segment((x, y - 0.6), (x, y - 1.55), width=1.1)
        c.rounded_rect(x - 0.42, y - 2.4, x + 0.42, y - 1.55, 0.1, fill=("#DCE9F7", "#E3F1DD", "#F7E3E3")[i], width=0.9)
        c.label((x, y - 1.98), r"\mathrm{" + "ACG"[i] + "}", pos="center", gap=0)
        if i:
            m = x - 2.4
            atoms = {"p": (m, y, p_), "l": (m - 1.05, y, o_), "r": (m + 1.05, y, o_), "u": (m, y + 1.05, o_), "d": (m, y - 1.05, o_ + r"^{-}")}
            c.circle((m, y), 0.36, fill=tint(P, 0.5), color=None)
            flat(c, atoms, [("p", "l", 1), ("p", "r", 1), ("p", "u", 2), ("p", "d", 1)], back=0.25, colours={"d": RED})
            c.segment((sugars[i - 1] + 0.76, y + 0.05), (m - 1.05 - 0.22, y), width=1.1)
            c.segment((m + 1.05 + 0.22, y), (x - 0.76, y + 0.05), width=1.1)
    for x, q in ((sugars[0], -1), (sugars[2], 1)):
        c.segment((x + q * 0.76, y + 0.05), (x + q * 1.15, y), width=1.1)
        for k in range(3):
            c.circle((x + q * (1.25 + 0.12 * k), y), 0.028, fill="ink", color=None)


@figure("i1-09-check-energy-in-a-bond", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="Four numbered sentences. 1: Breaking the last bond of ATP gives the energy. 2: The new bonds and the water give back more than "
            "the old bonds cost. 3: ATP is ready to burst at any time. 4: Without an enzyme ATP reacts slowly with water.")
def sentences(c):
    page(c, 0.95 * FULL, 1.75)
    words = ("Breaking the last bond of ATP gives the energy.", "New bonds and water give back more than the old ones cost.",
             "ATP is ready to burst at any time.", "Without an enzyme, ATP reacts slowly with water.")
    for i, w in enumerate(words):
        y = 3.75 - 1.05 * i
        c.rounded_rect(0.95, y - 0.4, 12.7, y + 0.4, 0.1, fill=PAPER, color="muted", width=0.7)
        c.circle((0.45, y), 0.3, fill="white", width=0.9)
        c.label((0.45, y), str(i + 1), pos="center", gap=0, size="small")
        c.text((1.2, y), w, pos="right", gap=0, size="small")
