"""O2, Chapter 11, fig:dzn-lab-skeletons. Eight dyes for the count of double bonds: five from plants, three from the factory.

The chain of the plants has 32 atoms: C16, C1 to C15, C15' to C1', C16'. The double bonds follow the usual numbers of the carotenoids."""

import numpy as np
from _o2 import page
from _o2_11 import KEKULE, Ring, at_angle, bond, bridge, group, line, minus, tag

from chb.figlib import FULL, figure

H = 3.6
B = 0.42      # the chains
D = 0.33      # the azo dyes
PHYTOENE = (1, 5, 9, 13, 15)


def chain(c, y, more=(), rings=False):
    """One dye of a plant. more gives the first atoms of the new double bonds, counted from the left end; both ends are the same but for these."""
    mid = np.array([1.35 + 15.5 * B * at_angle(30)[0], y])
    at = lambda k: np.array([1.35 + k * B * at_angle(30)[0], y + (0.25 if k % 2 else -0.25) * B])
    other = lambda p: 2 * mid - p
    first = [k for k in PHYTOENE] + [30 - k for k in PHYTOENE if k != 15] + list(more)
    for k in range(7 if rings else 0, 24 if rings else 31):
        bond(c, at(k), at(k + 1), 2 if k in first else 1, first=0, last=0, side=1 if k <= 15 else -1)
    for k in (9, 13) if rings else (1, 5, 9, 13):
        for turn in (lambda p: p, other):
            line(c, turn(at(k)), turn(at(k) + B * at_angle(90)))
    if rings:
        o = at(6) + B * at_angle(210)
        v = [o + B * at_angle(30 + 60 * k) for k in range(6)]          # v[0] is C6, v[1] is C1 and v[5] is C5
        for turn in (lambda p: p, other):
            line(c, turn(at(7)), *[turn(p) for p in v[:]])
            bond(c, turn(v[5]), turn(v[0]), 2, first=0, last=0, side=1)
            for a in (65, 115):
                line(c, turn(v[1]), turn(v[1] + 0.85 * B * at_angle(a)))
            line(c, turn(v[5]), turn(v[5] + 0.85 * B * at_angle(-30)))


def salt(c, r, k, letters="SO3"):
    """An acid group without its proton: a minus stands beside the letters."""
    p = r.guest(k, letters, far=1.15)
    left = r.unit(k)[0] < -0.3
    minus(c, p + np.array([-0.62 if left else 0.62, 0.2]))


def naphthol(c, s):
    """The second half of F D and C yellow 6 and red 40: naphthalene with OH beside the bridge and the sulfur group at the far end."""
    s.guest(6, "OH", side="left", far=0.95)
    t = Ring(c, *(s.o + 3 ** 0.5 * s.b * at_angle(-60)), s.b, ((2, 3), (4, 5)))
    salt(c, t, 3)


def tartrazine(c, x, y):
    r = Ring(c, x, y, D, KEKULE)
    salt(c, r, 5)
    n = r.out(2)
    m = n + D * at_angle(-30)
    q = m + D * at_angle(30)
    bond(c, r[2], n, first=0)
    bond(c, n, m, 2, first=0.14, last=0.14)
    bond(c, m, q, last=0)
    group(c, n, "N")
    group(c, m, "N")
    o = q + 0.9 * D * at_angle(30)
    c4, c3, n2, n1, c5 = (o + 0.9 * D * at_angle(210 + 72 * k) for k in range(5))
    bond(c, c4, c3, 1, first=0, last=0)
    bond(c, c3, n2, 2, first=0, last=0.13, side=1)
    bond(c, n2, n1, 1, first=0.13, last=0.13)
    bond(c, n1, c5, 1, first=0.13, last=0)
    bond(c, c5, c4, 2, first=0, last=0, side=1)
    group(c, n1, "N")
    group(c, n2, "N")
    h = c5 + 1.05 * D * at_angle(138)
    bond(c, c5, h, first=0, last=0.15)
    group(c, h, "OH", side="left")
    a = c3 + 1.1 * D * at_angle(282)
    bond(c, c3, a, first=0, last=0.15)
    group(c, a, "CO2")
    minus(c, a + (0.62, 0.2))
    u = at_angle(66)
    t = Ring(c, *(n1 + 2.05 * D * u), D, KEKULE, turn=-24)
    bond(c, n1, t[4], first=0.14, last=0)
    salt(c, t, 1)


@figure("o2-11-lab-eight-skeletons", size=(FULL, H), aspect="auto", kind="structure",
        alt="Eight drawings with sticks. A to E are long chains of carbon atoms, one below the other, with more and more double bonds in the middle. E has a ring at each end. F, G and H are azo dyes. "
            "F has a ring of six atoms, N=N and a ring of five atoms with two nitrogen atoms; one more ring of six stands on one of them. G and H have a ring of six atoms, N=N and two rings that share a side.")
def eight(c):
    page(c, FULL, H)
    for k, (letter, more) in enumerate((("A", ()), ("B", (11,)), ("C", (11, 19)), ("D", (7, 11, 19, 23)), ("E", (7, 11, 19, 23)))):
        y = 8.55 - 0.98 * k - (0.38 if letter == "E" else 0)
        tag(c, letter, 0.35, y)
        chain(c, y, more, rings=letter == "E")
    y = 0.95
    tag(c, "F", 0.35, y + 1.3)
    tartrazine(c, 1.5, y)
    for letter, x in (("G", 5.75), ("H", 10.4)):
        tag(c, letter, x - 0.9, y + 1.3)
        r, s, *_ = bridge(c, x, y, D)
        salt(c, r, 5)
        naphthol(c, s)
        if letter == "H":
            r.guest(1, "OCH3", far=0.95, side="left")
            r.guest(4, "CH3", far=0.95)
