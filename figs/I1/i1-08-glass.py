"""I1, Chapter 8, Section 4: a crystal and a glass, the cut bridge, the stiffness of three glasses, and the flow of a pane."""

import math
import random

import numpy as np
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

from _i1_08 import DOWN, MARK, OXYGEN, R3, UP, box, ce, cross, page

COLOURS = "real"   # dark mode of the site keeps them

SI = el.colour("Si")
YEAR = 365.25 * 86400                                      # s
GLASS = "#DCEBEA"
# log10 of the viscosity in poise = A + B/(t - C), Table 7 of the paper of 1974 (glasses 710 and 711) and, in Pa s, the
# certificate of glass 717a; then the range of the measurements in degrees Celsius
WINDOW, LEAD, BORO = (-3.008, 4669, 242.9, 511, 660), (-4.360, 5740, 88.8, 396, 536), (-2.5602, 4852.2, 192.462, 540, 1000)


def stiff(glass, t):
    """log10 of the viscosity in Pa s at t degrees Celsius."""
    a, b, c = glass[:3]
    return a + b / (t - c)


def where(glass, log):
    a, b, c = glass[:3]
    return c + b / (log - a)


assert [round(where(g, 6.6)) for g in (WINDOW, LEAD, BORO)] == [729, 613, 722]


# ------------------------------------------------------------------------------------ a net with three bonds at each atom
def honeycomb(nx, ny):
    """A net of rings of six on a torus: places, bonds, and the size of the torus. The bond has the length 1."""
    at, name = [], {}
    for j in range(ny):
        for i in range(nx):
            for s in (0, 1):
                name[i, j, s] = len(at)
                at.append((R3 * (i + 0.5 * (j % 2)), 1.5 * j + s))
    bonds = set()
    for j in range(ny):
        for i in range(nx):
            a = name[i, j, 0]
            low = (j - 1) % ny
            k = i if j % 2 else i - 1
            for b in (name[i, j, 1], name[k % nx, low, 1], name[(k + 1) % nx, low, 1]):
                bonds.add((a, b))
    return np.array(at, float), bonds, np.array([R3 * nx, 1.5 * ny])


def apart(p, q, size):
    d = q - p
    return d - size * np.round(d / size)


def relax(at, bonds, size, steps=250):
    """Pull the bonds to the length 1 and the second neighbours to the distance of three equal angles."""
    pairs = np.array(sorted(bonds))
    mates = {}
    for a, b in bonds:
        mates.setdefault(a, []).append(b)
        mates.setdefault(b, []).append(a)
    second = np.array([(m[i], m[j]) for m in mates.values() for i in range(3) for j in range(i)])
    for _ in range(steps):
        push = np.zeros_like(at)
        for two, want, k in ((pairs, 1.0, 0.18), (second, R3, 0.05)):
            d = apart(at[two[:, 0]], at[two[:, 1]], size)
            r = np.linalg.norm(d, axis=1)[:, None]
            f = k * (r - want) * d / r
            np.add.at(push, two[:, 0], f)
            np.add.at(push, two[:, 1], -f)
        at = (at + push) % size
    return at


def shake(at, bonds, size, turns, seed):
    """Turn bonds by a right angle, one after the other: a ring of six neighbours loses or gains an atom each time."""
    rng = random.Random(seed)
    bonds = {tuple(sorted(b)) for b in bonds}
    done = 0
    while done < turns:
        a, b = rng.choice(sorted(bonds))
        na = [q for p in bonds if a in p for q in p if q not in (a, b)]
        nb = [q for p in bonds if b in p for q in p if q not in (a, b)]
        if len(set(na + nb)) < 4:
            continue
        d = apart(at[a], at[b], size)
        turn = lambda q, d=d, a=a: d[0] * apart(at[a], at[q], size)[1] - d[1] * apart(at[a], at[q], size)[0]   # noqa: E731
        ca, cb = max(na, key=turn), min(nb, key=turn)
        new = {tuple(sorted(x)) for x in ((a, cb), (b, ca))}
        if new & bonds:
            continue
        bonds = (bonds - {tuple(sorted((a, ca))), tuple(sorted((b, cb)))}) | new
        at = relax(at, bonds, size, 60)
        done += 1
    return relax(at, bonds, size, 1500), bonds


def draw_net(c, at, bonds, size, x0, y0, w, h, k):
    """The part of the net that lies in a window of the page, with the ends of its bonds."""
    ends, balls = [], set()
    for a, b in bonds:
        for mx in (-1, 0, 1):
            for my in (-1, 0, 1):
                p = at[a] + size * (mx, my)
                q = p + apart(at[a], at[b], size)
                p2, q2 = np.array((x0, y0)) + k * p, np.array((x0, y0)) + k * q
                inside = [x0 < v[0] < x0 + w and y0 < v[1] < y0 + h for v in (p2, q2)]
                if not any(inside):
                    continue
                m = (p2 + q2) / 2
                start, end = (p2, q2) if all(inside) else ((p2, p2 + 0.62 * (q2 - p2)) if inside[0] else (q2, q2 + 0.62 * (p2 - q2)))
                c.segment(start, end, color="#6B7280", width=1.2)
                ends.append(m)
                balls |= {tuple(np.round(v, 5)) for v, i in zip((p2, q2), inside, strict=True) if i}
    for m in ends:
        c.circle(m, 0.075, fill=OXYGEN, width=0.35)
    for v in sorted(balls):
        c.circle(v, 0.14, fill=SI, width=0.55)


@figure("i1-08-glass-against-quartz", size=(FULL, 2.6), kind="crystal",
        alt="Two nets drawn flat, each large pale atom with three red oxygen atoms around it. Left, a crystal: every ring has six pale atoms "
            "and the pattern repeats. Right, a glass: every pale atom again has three red neighbours, but the rings have four, "
            "five, six, seven or eight members and nothing repeats.")
def glass_against_quartz(c):
    page(c, FULL, 2.6)
    k = 0.62
    at, bonds, size = honeycomb(10, 8)
    draw_net(c, at + (0.35, 0.35), bonds, size, 0.25, 0.75, 6.1, 5.7, k)
    at2, bonds2 = shake(at, bonds, size, 45, 8)
    n = [0] * len(at2)
    for a, b in bonds2:
        n[a] += 1
        n[b] += 1
    assert set(n) == {3}
    draw_net(c, at2, bonds2, size, 7.1, 0.75, 6.1, 5.7, k)
    for x, words in ((3.3, "crystal"), (10.15, "glass")):
        c.text((x, 0.25), words, pos="center", gap=0, size="footnotesize")


@figure("i1-08-soda-cuts-a-bridge", size=(FULL, 1.8), kind="drawing",
        alt="Left, two silicon atoms with four oxygen atoms each; one oxygen is a bridge between them, and an oxide ion with two sodium ions "
            "comes near. An arrow. Right, no bridge: each silicon atom has four oxygen atoms of its own, the two that face each other "
            "carry a negative charge, and the two sodium ions sit between them.")
def soda(c):
    page(c, FULL, 1.8)

    def group(x, y, side, last, r=0.72):
        """Silicon with three corners away from the partner and the fourth oxygen at `last`."""
        for a in (100, 180, 260):
            p = (x + side * r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
            q = (x + side * 1.42 * r * math.cos(math.radians(a)), y + 1.42 * r * math.sin(math.radians(a)))
            c.segment((x, y), q, color="#6B7280", width=1.3)
            c.circle(p, 0.17, fill=OXYGEN, width=0.5)
        c.segment((x, y), last, color="#6B7280", width=1.3)

    def big(x, y):
        c.circle((x, y), 0.24, fill=SI, width=0.6)

    y = 2.6
    bridge = (2.6, y + 0.18)
    group(1.75, y, 1, bridge)
    group(3.45, y, -1, bridge)
    c.circle(bridge, 0.17, fill=tint(MARK, 0.2), width=0.6)
    big(1.75, y)
    big(3.45, y)
    c.label((bridge[0], bridge[1] + 0.2), r"\text{bridge}", pos="above", gap=2, size="footnotesize")
    c.circle((2.6, 1.15), 0.2, fill=OXYGEN, width=0.6)
    for x in (2.05, 3.15):
        el.atom(c, (x, 0.95), "Na", r=0.24, show="none")
    c.label((3.55, 0.95), r"2\,\mathrm{Na^{+}},\ \mathrm{O^{2-}}", pos="right", gap=0, size="footnotesize")
    c.arrow((2.6, 1.42), (2.6, 2.3), color="muted", width=1.2)
    c.arrow((5.5, y), (6.7, y), width=1.6)
    a, b = (9.05, y), (11.45, y)
    group(*a, 1, (a[0] + 0.72, y + 0.12))
    group(*b, -1, (b[0] - 0.72, y - 0.12))
    for p, s in (((a[0] + 0.72, y + 0.12), 1), ((b[0] - 0.72, y - 0.12), 1)):
        c.circle(p, 0.17, fill=tint(MARK, 0.2) if p[0] < 10 else OXYGEN, width=0.6)
        c.label((p[0], p[1] + 0.17 * s), r"-", pos="above", gap=1, size="footnotesize")
    big(*a)
    big(*b)
    for p in ((10.25, y + 0.95), (10.25, y - 0.95)):
        el.atom(c, p, "Na", r=0.24, show="none")
        c.label((p[0] + 0.25, p[1]), ce("Na^+"), pos="right", gap=2, size="footnotesize")
    c.text((2.6, 0.3), "one shared corner", pos="center", gap=0, size="footnotesize")
    c.text((10.25, 0.3), "two free corners", pos="center", gap=0, size="footnotesize")


@figure("i1-08-make-a-glass-less-hot", size=(FULL, 2.9), kind="graph",
        alt="A graph of the viscosity over the temperature from 400 to 1000 degrees Celsius on a scale of powers of ten. Three falling curves: "
            "lead glass lies lowest, window glass and borosilicate glass farther right. A level line marks where a glass sags under its own weight; "
            "the lead glass crosses it at 613 degrees and the window glass at 729.")
def less_hot(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (400, 1000), (3, 15), box=(1.35, 0.85, 12.9, 6.7))
    f.axes("", "", "", "", xticks=(400, 500, 600, 700, 800, 900, 1000), yticks=[], over=0.15)
    for n in (3, 6, 9, 12, 15):
        p = f(400, n)
        c.line(p, (f(1000, n)[0], p[1]), color="light")
        c.label(p, rf"10^{{{n}}}", pos="left", gap=4, size="footnotesize")
    c.label((1.45, 7.05), r"\eta\ (\mathrm{Pa\,s})", pos="right", gap=0, size="footnotesize")
    c.label((12.9, 0.12), r"\text{temperature}\ (\text{°C})", pos="left", gap=0, size="footnotesize")
    c.segment(f(400, 6.6), f(1000, 6.6), dash="dashed", color="muted", width=0.9)
    c.text(f(1000, 6.6), "sags under its own weight", pos="above left", gap=3, size="footnotesize", color="muted")
    for glass, colour, words, at in ((LEAD, DOWN, "lead glass", (410, 9.6)), (WINDOW, MARK, "window glass", (560, 13.4)),
                                     (BORO, UP, "borosilicate glass", (705, 8.6))):
        lo, hi = glass[3:]
        for a, b, dash in ((max(400, where(glass, 14.9)), lo, "dashed"), (max(lo, where(glass, 14.9)), hi, "solid"), (hi, min(1000, where(glass, 3)), "dashed")):
            if b > a:
                ts = np.linspace(a, b, 60)
                c.path([f(t, stiff(glass, t)) for t in ts], color=colour, width=2.0, dash=dash)
        c.text(f(*at), words, pos="right", gap=0, size="footnotesize", color=colour)
    for glass, colour, words in ((LEAD, DOWN, "613"), (WINDOW, MARK, "729")):
        t = where(glass, 6.6)
        c.circle(f(t, 6.6), 0.1, fill=colour, width=0.6)
        c.segment(f(t, 3), f(t, 6.6), dash="dashed", color=colour, width=0.7)
        c.label(f(t, 3), words, pos="above right", gap=2, size="footnotesize", color=colour)


@figure("i1-08-window-thickness", size=(0.95 * FULL, 2.7), kind="graph",
        alt="A graph on two scales of powers of ten: the time in years that a pane needs to become one percent shorter over the viscosity from "
            "ten to the 12 to ten to the 26 Pa s. A straight line rises. Level lines mark a day, the 800 years of a church, and the age of the "
            "Earth. The point for a cool church, ten to the 24, lies above the age of the Earth.")
def window_time(c):
    page(c, 0.95 * FULL, 2.7)
    f = ph.Frame(c, (12, 26), (-4, 14), box=(1.45, 0.85, 12.3, 6.2))
    f.axes("", "", "", "", xticks=[], yticks=[], over=0.15)
    for n in range(12, 27, 2):
        c.line(f(n, -4), f(n, 14), color="light")
        c.label(f(n, -4), rf"10^{{{n}}}", pos="below", gap=4, size="footnotesize")
    for n in range(-3, 13, 3):
        c.label(f(12, n), rf"10^{{{n}}}", pos="left", gap=4, size="footnotesize")
    years = lambda log: math.log10(0.01 * 3 * 10 ** log / (2500 * 9.81) / YEAR)              # noqa: E731
    assert abs(10 ** years(24) / 3.9e10 - 1) < 0.02
    church = math.log10(800 * YEAR * 2500 * 9.81 / 0.03)
    assert abs(where(WINDOW, church) - 480) < 5, where(WINDOW, church)
    c.path([f(12, years(12)), f(26, years(26))], width=2.0, color=MARK)
    for v, words in ((math.log10(1 / 365.25), "one day"), (math.log10(800), "800 years, the age of a church"), (math.log10(4.54e9), "the age of the Earth")):
        c.segment(f(12, v), f(26, v), dash="dashed", color="muted", width=0.8)
        c.text(f(12, v) if v > 5 else f(26, v), words, pos="above right" if v > 5 else "above left", gap=3, size="footnotesize", color="muted")
    c.circle(f(church, math.log10(800)), 0.1, fill=DOWN, width=0.6)
    c.label(f(church, math.log10(800)), r"\text{about 480 °C}", pos="below right", gap=5, size="footnotesize", color=DOWN)
    c.circle(f(24, years(24)), 0.12, fill=UP, width=0.6)
    c.label(f(24, years(24)), r"\text{a cool church}", pos="above left", gap=5, size="footnotesize", color=UP)
    c.label((1.55, 6.5), r"\text{years for one percent}", pos="right", gap=0, size="footnotesize")
    c.label((12.4, 0.12), r"\eta\ (\mathrm{Pa\,s})", pos="left", gap=0, size="footnotesize")


def pane(c, x, y, h, top, bottom, fill=GLASS):
    """A pane cut through: its width is `top` above and `bottom` below."""
    c.polygon([(x - bottom / 2, y), (x + bottom / 2, y), (x + top / 2, y + h), (x - top / 2, y + h)], fill=fill, width=0.9)


@figure("i1-08-misconception-glass-liquid", size=(FULL, 2.3), kind="drawing",
        alt="Left, crossed out in red: a pane cut through that was even in the year 1200 and has run down to a thick foot in the year 2000. "
            "Right: a round sheet of glass from a workshop, uneven from the first day, and a pane cut from it, set with its thick edge below, "
            "which looks the same after 800 years.")
def wrong_glass(c):
    page(c, FULL, 2.3)
    box(c, 0.1, 0.1, 6.55, 5.74)
    box(c, 6.9, 0.1, 13.36, 5.74)
    pane(c, 1.7, 1.3, 3.7, 0.5, 0.5)
    y = np.linspace(0, 1, 30)
    w = 0.2 + 0.55 * (1 - y) ** 5
    c.polygon([(4.9 - a, 1.3 + 3.7 * b) for a, b in zip(w, y, strict=True)] + [(4.9 + a, 1.3 + 3.7 * b) for a, b in reversed(list(zip(w, y, strict=True)))], fill=GLASS, width=0.9)
    c.arrow((2.5, 3.1), (3.9, 3.1), width=1.5)
    for x, words in ((1.7, "1200"), (4.9, "2000")):
        c.label((x, 0.75), words, pos="center", gap=0, size="footnotesize")
    cross(c, 0.4, 0.4, 6.25, 5.44)
    c.circle((8.35, 3.2), 1.25, fill=GLASS, width=0.9)
    for r in (0.35, 0.7, 1.0):
        c.circle((8.35, 3.2), r, fill=None, color="#8FB3B0", width=0.7)
    c.circle((8.35, 3.2), 0.13, fill="#8FB3B0", color=None)
    c.path([(8.55, 2.55), (9.2, 2.55), (9.2, 3.75), (8.55, 3.75), (8.55, 2.55)], dash="dashed", color="ink", width=0.9)
    c.text((8.35, 0.75), "made uneven", pos="center", gap=0, size="footnotesize")
    c.arrow((9.75, 3.2), (10.5, 3.2), width=1.5)
    for x, words in ((11.2, "1200"), (12.6, "2000")):
        pane(c, x, 1.3, 3.7, 0.32, 0.72)
        c.label((x, 0.75), words, pos="center", gap=0, size="footnotesize")


@figure("i1-08-check-does-glass-flow", size=(0.8 * FULL, 1.75), kind="drawing",
        alt="Eight panes of one window, cut through, with the numbers 1 to 8. Panes 1, 3, 4, 6 and 8 are thicker at the bottom. Panes 2, 5 and 7 "
            "are thicker at the top.")
def eight_panes(c):
    page(c, 0.8 * FULL, 1.75)
    thick_top = (2, 5, 7)
    small, large = (0.26, 0.34, 0.3, 0.22, 0.28, 0.36, 0.3, 0.26), (0.6, 0.68, 0.5, 0.62, 0.56, 0.62, 0.7, 0.52)
    for i in range(8):
        x = 0.75 + 1.33 * i
        a, b = small[i], large[i]
        top, bottom = (b, a) if i + 1 in thick_top else (a, b)
        pane(c, x, 0.85, 3.3, top, bottom)
        c.label((x, 0.35), str(i + 1), pos="center", gap=0, size="footnotesize")
