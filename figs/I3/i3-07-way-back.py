"""I3, Chapter 7, Section 5: fig:oxa-leaves, fig:oxa-opposite, fig:oxa-mixed, fig:oxa-crowd, fig:oxa-balance, fig:oxa-check-pair."""

import math

from _i3 import CARBON, EDGE, GIFT, HYDROGEN, PHOSPHINE, WRONG, bold, ce, page, panel, say
from _i3_07 import BACK, DOWN, FRONT, LEFT, LETTERS, NEW, OLD, RIGHTWARD, UP, built
from _i3_complex import draw
from chb.figlib import FULL, figure, tint

DISC = "#CBD5E1"


def ball(c, p, r, word, fill, hue):
    c.circle(p, r, fill=fill, color=hue, width=1.2)
    say(c, *p, word)


def metal(c, x, y, word="M"):
    ball(c, (x, y), 0.38, word, DISC, EDGE)


def methyl(c, p, heavy=False):
    ball(c, p, 0.4, ce("CD3" if heavy else "CH3"), tint(NEW if heavy else CARBON, 0.72), NEW if heavy else CARBON)


def way(x, y, a, far):
    return x + far * math.cos(math.radians(a)), y + far * math.sin(math.radians(a))


def square(c, x, y, methyls, others, far=1.25, joined=False, word="L"):
    """A flat metal with two methyl groups and two other neighbours at the given angles."""
    p, q = (way(x, y, a, far) for a in methyls)
    for a in others:
        r = way(x, y, a, far)
        c.segment((x, y), r, color=OLD, width=2.2)
        ball(c, r, 0.3, word, tint(PHOSPHINE, 0.72), PHOSPHINE)
    for r in (p, q):
        c.segment((x, y), r, color=NEW, width=2.2, dash="dashed" if joined else "solid")
    if joined:
        c.segment(p, q, color=NEW, width=2.2, dash="dashed")
    for r in (p, q):
        methyl(c, r)
    metal(c, x, y)
    return p, q


@figure("i3-07-leaves-as-one", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Three stages. A metal with two methyl groups side by side and two other neighbours. At the top of the hill the two methyl groups are close, with dashed lines "
            "between them and to the metal. After it ethane is free, and the metal has two neighbours left.")
def leaves(c):
    page(c, FULL, 2.2)
    square(c, 2.0, 2.6, (135, 45), (225, 315))
    square(c, 6.73, 2.6, (116, 64), (212, 328), joined=True)
    x, y = 11.4, 2.6
    for a in (180, 0):
        r = way(x, y, a, 1.25)
        c.segment((x, y), r, color=OLD, width=2.2)
        ball(c, r, 0.3, "L", tint(PHOSPHINE, 0.72), PHOSPHINE)
    metal(c, x, y)
    c.segment((x - 0.5, 4.5), (x + 0.5, 4.5), color=NEW, width=2.6)
    methyl(c, (x - 0.55, 4.5))
    methyl(c, (x + 0.55, 4.5))
    for u in (4.4, 9.05):
        c.arrow((u - 0.42, 2.9), (u + 0.42, 2.9), color="ink", width=1.6)
    for u, title, words in ((2.0, "side by side", r"number $+2$, d$^8$"), (6.73, "top of the hill", "one old bond, two old ends"), (x, "gone as one", r"number $0$, d$^{10}$")):
        say(c, u, 0.9, bold(title))
        say(c, u, 0.38, words if u != 6.73 else "three atoms at once")


@figure("i3-07-opposite-cannot", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Left a square with the two methyl groups opposite each other, 410 picometres apart, with a cross on the way to ethane. An arrow leads to the square with the two "
            "side by side, 290 picometres apart. From there ethane, with about 150 picometres, can leave.")
def opposite(c):
    page(c, FULL, 2.35)
    square(c, 2.2, 3.1, (180, 0), (90, 270), far=1.3)
    p, q = square(c, 8.0, 2.75, (135, 45), (225, 315), far=1.3)
    c.arrow(((p[0] + q[0]) / 2, 4.42), (p[0], 4.42), color=EDGE, width=0.9)
    c.arrow(((p[0] + q[0]) / 2, 4.42), (q[0], 4.42), color=EDGE, width=0.9)
    say(c, 8.0, 4.78, "about 290 pm")
    c.arrow((2.2, 5.0), (0.9, 5.0), color=EDGE, width=0.9)
    c.arrow((2.2, 5.0), (3.5, 5.0), color=EDGE, width=0.9)
    say(c, 2.2, 5.38, "about 410 pm")
    c.arrow((4.4, 3.1), (6.1, 3.1), color="ink", width=1.6)
    say(c, 5.25, 3.5, "must first")
    say(c, 5.25, 2.7, "change places")
    c.arrow((9.75, 3.1), (10.9, 3.1), color="ink", width=1.6)
    c.segment((11.75, 3.1), (12.75, 3.1), color=NEW, width=2.6)
    methyl(c, (11.7, 3.1))
    methyl(c, (12.8, 3.1))
    say(c, 12.25, 3.95, "about 150 pm")
    say(c, 2.2, 0.75, bold("opposite: no way out"), color=WRONG)
    say(c, 8.0, 0.75, bold("side by side: possible"))
    say(c, 12.25, 0.75, bold("ethane"))


@figure("i3-07-mixed-label-test", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two complexes in one flask, one with two light methyl groups, one with two heavy ones. If each metal gives its own pair away, only light and heavy ethane "
            "form, 50 and 50. If the methyl groups mix first, light, mixed and heavy ethane form as 25, 50 and 25.")
def mixed(c):
    page(c, FULL, 2.55)
    say(c, 1.9, 6.0, bold("in one flask"))
    for y, heavy in ((3.95, False), (0.95, True)):
        for a in (145, 35):
            r = way(1.9, y, a, 1.25)
            c.segment((1.9, y), r, color=OLD, width=2.2)
            methyl(c, r, heavy)
        metal(c, 1.9, y)
    say(c, 1.9, 2.8, "and as many of")
    for x0, title, share in ((4.3, "each gives its own pair", (50, 0, 50)), (8.95, "the methyl groups mix first", (25, 50, 25))):
        panel(c, x0, 0.15, x0 + 4.4, 6.3)
        say(c, x0 + 2.2, 5.95, bold(title))
        for k, (word, n) in enumerate(zip(("CH3CH3", "CH3CD3", "CD3CD3"), share, strict=True)):
            x = x0 + 0.8 + 1.4 * k
            say(c, x, 0.55, ce(word), size="small")
            hue = (CARBON, HYDROGEN, NEW)[k]
            if n:
                c.rounded_rect(x - 0.4, 1.0, x + 0.4, 1.0 + 0.078 * n, 0.02, fill=tint(hue, 0.6), color=hue, width=1)
            say(c, x, 1.3 + 0.078 * n, f"{n} \\%")
        c.segment((x0 + 0.25, 1.0), (x0 + 4.15, 1.0), color="ink", width=0.9)


@figure("i3-07-crowd-pushes-out", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two drawings of one metal with two methyl groups and a neighbour that holds with two arms. Left the arms are close together and the methyl groups far apart. "
            "Right the arms are spread wide and push the methyl groups toward each other.")
def crowd(c):
    page(c, FULL, 2.35)
    for x, wide, near, title in ((3.2, 72, 94, "a narrow holder"), (10.2, 112, 76, "a wide holder")):
        y = 3.05
        arms = [way(x, y, 270 - s * wide / 2, 1.35) for s in (-1, 1)]
        for k, r in enumerate(arms):
            c.segment((x, y), r, color=OLD, width=2.2)
            c.circle(way(*r, 270 + (1 if k == 0 else -1) * 60, 0.55), 0.42, fill=tint(PHOSPHINE, 0.86), color=PHOSPHINE, width=0.9)
        for r in arms:
            ball(c, r, 0.3, "P", tint(PHOSPHINE, 0.6), PHOSPHINE)
        c.path([(arms[1][0] + (arms[0][0] - arms[1][0]) * t, arms[0][1] - 0.32 - 0.5 * math.sin(math.pi * t)) for t in (0.12 + 0.76 * j / 20 for j in range(21))],
               color=PHOSPHINE, width=1.6)
        for s in (-1, 1):
            r = way(x, y, 90 + s * near / 2, 1.35)
            c.segment((x, y), r, color=NEW, width=2.2)
            methyl(c, r)
            if wide > 90:
                c.arrow(way(x, y, 90 + s * (near / 2 + 50), 1.4), way(x, y, 90 + s * (near / 2 + 26), 1.4), color="ink", width=1.5)
        metal(c, x, y)
        say(c, x, 5.25, "far apart" if wide < 90 else "close together")
        say(c, x, 0.4, bold(title))


@figure("i3-07-balance-of-both-ways", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Bars in kilojoules per mole. Hydrogen costs 436 for its bond and 39 for the lost disorder, 475 in all. Two bonds of 220 give 440, and hydrogen leaves. Two of 238 "
            "give 476, and the two sides are even. Two of 260 give 520, and hydrogen stays.")
def balance(c):
    page(c, FULL, 2.3)
    x0, s = 3.7, 0.0128
    c.segment((x0 + s * 475, 0.75), (x0 + s * 475, 5.4), color=HYDROGEN, width=1.1, dash="dashed")
    y = 4.75
    say(c, x0 - 0.2, y, "to be paid", pos="left")
    for a, b, word, hue in ((0, 436, "H−H 436", HYDROGEN), (436, 475, "", GIFT)):
        c.rounded_rect(x0 + s * a, y - 0.34, x0 + s * b, y + 0.34, 0.02, fill=tint(hue, 0.65), color=hue, width=1)
        if word:
            say(c, x0 + s * (a + b) / 2, y, word)
    say(c, x0 + s * 475 + 0.15, y, "disorder 39, in all 475", pos="right")
    for k, (n, word) in enumerate(((220, "hydrogen leaves"), (238, "both ways open"), (260, "hydrogen stays"))):
        y = 3.55 - 1.1 * k
        say(c, x0 - 0.2, y, f"two bonds of {n}", pos="left")
        for j in range(2):
            c.rounded_rect(x0 + s * n * j, y - 0.34, x0 + s * n * (j + 1), y + 0.34, 0.02, fill=tint(OLD, 0.68), color=OLD, width=1)
            say(c, x0 + s * n * (j + 0.5), y, f"M−H {n}")
        say(c, x0 + s * max(2 * n, 475) + 0.15, y, f"{2 * n}, {word}", pos="right")
    say(c, x0 + 3.0, 0.35, "kJ/mol, at 25 °C and 1 bar of hydrogen")


@figure("i3-07-check-which-pair", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Three complexes. A: a square with two methyl groups opposite each other. B: a square with methyl and hydrogen side by side. C: an octahedron with "
            "hydrogen above and below, methyl on the right, chlorine on the left and two phosphines.")
def pair(c):
    page(c, FULL, 2.35)
    view = {"turn": 30, "tilt": 22, "scale": 0.55, "letters": LETTERS}
    for x, name, m in ((2.2, "A", built("Pd", ("CH3", LEFT), ("CH3", RIGHTWARD), ("P", FRONT), ("P", BACK))),
                       (6.7, "B", built("Pt", ("CH3", RIGHTWARD), ("H", BACK), ("P", FRONT), ("P", LEFT))),
                       (11.2, "C", built("Ir", ("H", UP), ("H", DOWN), ("CH3", RIGHTWARD), ("Cl", LEFT), ("P", FRONT), ("P", BACK)))):
        at = draw(c, (x, 3.1), m, **view)
        for k, (kind, _) in enumerate(m.atoms):
            if kind == "C":
                side = 1 if at[k][0] > x else -1
                say(c, at[k][0] + side * 0.2, at[k][1] + (0.92 if side > 0 else -0.86), ce("CH3"))
        say(c, x, 0.55, bold(name))
