"""I3, Chapter 4, the lab, the summary and the problems. fig:hap-eta-lab, fig:hap-summary, fig:hap-problem-eta, fig:hap-answer-eta,
fig:hap-problem-crystals, fig:hap-rate-laws."""

import math

from _i3 import CARBON, DISC, EDGE, GIFT, METAL, SHORE, bold, ce, page, panel, say
from _i3_held import ball, bond, chain, corners, skeleton

from chb.figlib import FULL, figure, tint

COLOURS = "real"


def clip(c, x, y, angle, s=0.62):
    """A paper clip that sits on a corner."""
    u = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    w = (-u[1], u[0])
    at = lambda a, b: (x + s * (a * u[0] + b * w[0]), y + s * (a * u[1] + b * w[1]))

    def bow(a, b, r, sign):
        return [at(a + sign * r * math.sin(math.radians(t)), b + r * math.cos(math.radians(t))) for t in range(0, 181, 15)]
    pts = [at(-0.2, 0.2), *bow(0.8, 0.0, 0.2, 1), *bow(-0.35, -0.02, 0.18, -1)[::-1], *bow(0.62, 0.05, 0.11, 1), at(-0.1, -0.06)]
    c.path(pts, color=METAL, width=1.5)


@figure("i3-04-sheet-of-the-eta-lab", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Above a square card for the metal and five skeletons with a dot at each corner: a chain of three, a chain of four, rings of five, six and eight. Below a ring of "
            "five with paper clips on three corners next to each other.")
def lab(c):
    page(c, FULL, 3.0)
    c.polygon([(0.2, 4.2), (3.0, 4.2), (3.0, 7.0), (0.2, 7.0)], fill=DISC, color=EDGE, width=1.2)
    say(c, 1.6, 5.75, "metal", size="normalsize")
    say(c, 1.6, 5.2, "8 cm wide", size="footnotesize")
    shapes = ((3, 4.6, 6.1, 0.75, "three"), (4, 4.6, 4.45, 0.75, "four"), (5, 7.15, 5.6, 0.85, "ring of five"), (6, 9.35, 5.6, 0.88, "ring of six"),
              (8, 11.95, 5.6, 1.1, "ring of eight"))
    for n, x, y, s, name in shapes:
        pts = chain(n, x, y, s) if n < 5 else corners(n, x, y, s, 90 if n < 8 else 112.5)
        if n > 4:
            c.polygon(corners(n, x, y, s + 0.24, 90 if n < 8 else 112.5), fill="white", color=SHORE, width=0.8, dash="dashed")
        skeleton(c, pts, n > 4, range(n), thick=1.6)
        say(c, x, y - 0.62 if n < 5 else 4.0, name, size="footnotesize")
    c.segment((0.2, 3.52), (13.3, 3.52), color="light", width=0.8)
    pts = corners(5, 4.6, 1.4, 0.95)
    c.polygon(corners(5, 4.6, 1.4, 1.2), fill="white", color=SHORE, width=0.8, dash="dashed")
    skeleton(c, pts, True, range(5), thick=1.6)
    for k in (4, 0, 1):
        a = 90 - 72 * k
        clip(c, pts[k][0] + 0.28 * math.cos(math.radians(a)), pts[k][1] + 0.28 * math.sin(math.radians(a)), a)
    say(c, 7.0, 2.2, "three clips on three corners", pos="right")
    say(c, 7.0, 1.7, r"next to each other: $\eta^3$", pos="right")
    say(c, 7.0, 1.0, "two corners stay free: one double bond", pos="right", color="mutedtext")


@figure("i3-04-summary-what-holds", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table: neighbour, atoms, electrons in the two counts, and a measured number. Ethene on platinum(II) 2, 2 and 2, C to C 139.3 pm. An alkyne 2, 2 and 2, angle "
            "161.5 degrees. Allyl 3, 3 and 4, 198 and 202 pm to nickel. Cyclobutadiene 4, 4 and 4, sides of 142.6 pm. Cp that walks 1, 1 and 2, one line. Benzene 6, 6 and 6, 173 pm.")
def summary(c):
    page(c, FULL, 2.55)
    xs = (0.2, 4.35, 6.2, 8.35)
    for x, words in zip(xs, ("neighbour", "atoms", "electrons", "somebody has measured"), strict=True):
        say(c, x, 6.1, bold(words), pos="right")
    say(c, xs[2], 5.68, "neutral, ions", pos="right", size="footnotesize", color="mutedtext")
    rows = (("ethene, on platinum(II)", 2, 2, r"C to C: $139.3 \pm 1.7$ pm"), ("an alkyne, on platinum(II)", 2, 2, r"it bends: $161.5^\circ$ and $163.7^\circ$"),
            ("allyl, on nickel", 3, 4, "Ni to C: 198 and 202 pm"), ("cyclobutadiene, on iron", 4, 4, "four equal sides: 142.6 pm"),
            ("Cp, on iron, walking", 5, 6, "warm: one line for five hydrogen"), ("benzene, on chromium", 6, 6, "Cr to the ring: 173 pm"))
    for k, (name, n, ions, words) in enumerate(rows):
        y = 4.95 - 0.87 * k
        if k == 4:
            n_ = r"$\eta^1$"
        c.segment((0.1, y + 0.435), (13.36, y + 0.435), color=SHORE if k == 0 else "light", width=0.8)
        say(c, xs[0], y, name, pos="right")
        say(c, xs[1], y, n_ if k == 4 else rf"$\eta^{n}$", pos="right")
        say(c, xs[2], y, "$1$, $2$" if k == 4 else f"${n}$, ${ions}$", pos="right")
        say(c, xs[3], y, words, pos="right")


PROBLEM = (("A", ce("(C3H5)Co(CO)3"), ((3, range(3)),)), ("B", ce("(C7H7)V(CO)3"), ((7, range(7)),)), ("C", ce("(C4H4)Fe(CO)3"), ((4, range(4)),)),
           ("D", ce("(C5H5)2W(CO)2"), ((5, range(5)), (5, (4, 0, 1)))))
HAVE = {"A": 9 + 6, "B": 5 + 6, "C": 8 + 6, "D": 6 + 4}


def cards(c, answer):
    page(c, FULL, 2.0)
    for k, (word, f, parts) in enumerate(PROBLEM):
        x = 1.72 + 3.34 * k
        panel(c, x - 1.6, 0.1, x + 1.6, 4.95)
        say(c, x - 1.35, 4.57, bold(word), pos="right")
        say(c, x, 3.9, f)
        for j, (n, hold) in enumerate(parts):
            two = len(parts) == 2
            u = x + (0.78 * (2 * j - 1) if two else 0)
            pts = chain(3, u, 2.35, 0.8) if n == 3 else corners(n, u, 2.35, {4: 0.78, 5: 0.6, 7: 0.86}[n], 45 if n == 4 else 90)
            skeleton(c, pts, n > 3, hold if answer else (), every=0.0 if answer else 0.09, dots=0.1, double=(2,) if answer and len(hold) < n else ())
            if answer:
                say(c, u, 1.15, rf"$\eta^{len(hold)}$", size="normalsize")
        if answer:
            need = [len(h) for _, h in parts]
            assert HAVE[word] + sum(need) == 18
            say(c, x, 0.5, f"${HAVE[word]} + {' + '.join(map(str, need))} = 18$")
        else:
            say(c, x, 0.9, "two rings of five" if word == "D" else {"A": "a chain of three", "B": "a ring of seven", "C": "a ring of four"}[word])
            say(c, x, 0.46, "18 electrons", size="footnotesize", color="mutedtext")


@figure("i3-04-problem-missing-eta", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Four cards, each with 18 electrons. A: a chain of three with cobalt and three carbon monoxide. B: a ring of seven with vanadium and three. C: a ring of four with "
            "iron and three. D: two rings of five with tungsten and two.")
def problem_eta(c):
    cards(c, False)


@figure("i3-04-answer-missing-eta", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="The four cards with dots. A eta three, 15 and 3. B eta seven, 11 and 7. C eta four, 14 and 4. D one ring eta five and one ring eta three with a free double bond, "
            "10 and 5 and 3. Each sum is 18.")
def answer_eta(c):
    cards(c, True)


@figure("i3-04-problem-two-crystals", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Two held alkynes. A: platinum(II) with three chlorides, triple bond 123.6 pm with an error of 1.5, angles 163.7 and 161.5 degrees. B: platinum(0) with two "
            "phosphines, 127.7 pm with an error of 2.5, bend 40 degrees.")
def crystals(c):
    page(c, FULL, 2.4)
    for x0, word, title, d, bends, words in ((0.1, "A", "platinum(II), three chlorides", 123.6, (180 - 163.7, 180 - 161.5), (r"$163.7^\circ$", r"$161.5^\circ$")),
                                             (6.83, "B", "platinum(0), two phosphines", 127.7, (40, 40), None)):
        panel(c, x0, 0.1, x0 + 6.53, 5.95)
        say(c, x0 + 0.25, 5.55, bold(word), pos="right")
        say(c, x0 + 0.7, 5.55, title, pos="right")
        x, y = x0 + 3.26, 1.9
        a = 0.0055 * d
        p, q = (x - a, y + 1.6), (x + a, y + 1.6)
        for (u, v), t, b in ((p, -1, bends[0]), (q, 1, bends[1])):
            lean = math.radians(b)
            e = (u + 1.15 * t * math.cos(lean), v + 1.15 * math.sin(lean))
            bond(c, (u, v), e, width=1.6)
            c.segment((u, v), (u + 1.3 * t, v), color="light", width=1.0, dash="dashed")
            ball(c, *e, "R", 0.24)
        for e in (p, q):
            bond(c, (x, y), e, width=1.7, colour=METAL, dash="dashed")
        bond(c, p, q, 3, width=1.5, gap=0.09)
        for e in (p, q):
            c.circle(e, 0.2, fill=tint(CARBON, 0.62), color=CARBON, width=1.1)
        ball(c, x, y, "Pt", 0.36)
        if words:
            for e, t, w in ((p, -1, words[0]), (q, 1, words[1])):
                say(c, e[0] + 0.35 * t, e[1] - 0.4, w, size="footnotesize", pos="right" if t > 0 else "left")
        else:
            say(c, q[0] + 0.35, q[1] - 0.4, r"bend $40^\circ$", size="footnotesize", pos="right")
        say(c, x, p[1] + 0.5, r"$%.1f \pm %.1f$ pm" % (d, 1.5 if word == "A" else 2.5))
        say(c, x, 0.95, r"the errors of the angles: a little more than $1^\circ$" if word == "A" else "for the bend no error is given", size="footnotesize", color="mutedtext")
        say(c, x, 0.5, "from a record" if word == "A" else "quoted from a page", size="footnotesize", color="mutedtext")


@figure("i3-04-problem-two-rate-laws", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The rate against the amount of L. Path A rises and becomes level, and with more carbon monoxide it is lower. Paths B and C are one straight line through zero.")
def laws(c):
    page(c, FULL, 2.6)
    a = lambda l, co: l / (0.35 * co + l)                               # k1[M] = 1 and k-1/k2 = 0.35, chosen numbers
    b = lambda l: 0.4 * l                                               # K k2 = k = 0.4, chosen numbers
    x, y = lambda l: 1.6 + 2.6 * l, lambda r: 1.15 + 3.9 * r
    c.segment((x(0), y(0)), (x(3.05), y(0)), color="ink", width=1.0)
    c.segment((x(0), y(0)), (x(0), y(1.3)), color="ink", width=1.0)
    c.segment((x(0), y(1)), (x(3), y(1)), color="light", width=0.9, dash="dashed")
    grid = [k / 60 for k in range(181)]
    for f, hue, dash in ((lambda l: a(l, 1), GIFT, "solid"), (lambda l: a(l, 4), GIFT, "dashed"), (b, "#C2410C", "solid")):
        c.path([(x(l), y(f(l))) for l in grid], color=hue, width=2.0, dash=dash)
    say(c, 1.4, y(1), "$1$", pos="left")
    say(c, 1.4, y(0), "$0$", pos="left")
    say(c, 0.2, 6.35, "rate, as a part of the level of path A", pos="right")
    say(c, x(1.5), 0.75, "amount of L, in units that we chose")
    for l in (0, 1, 2, 3):
        say(c, x(l), 0.98 - 0.2, f"${l}$", size="footnotesize") if l in (0, 3) else None
    say(c, x(3) + 0.25, y(b(3)) + 0.05, "paths B and C", pos="right", color="#C2410C")
    say(c, x(3) + 0.25, y(a(3, 1)) - 0.05, "path A", pos="right", color=GIFT)
    say(c, x(3) + 0.25, y(a(3, 4)) - 0.1, "path A, with four", pos="right", color=GIFT)
    say(c, x(3) + 0.25, y(a(3, 4)) - 0.55, "times as much CO", pos="right", color=GIFT)
