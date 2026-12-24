"""O2, Chapter 1, fig:mov-opening. Four foods and the molecule that gives most of the smell of each."""

import math

import numpy as np
from _o2 import page, tint
from _o2_01 import box, middle, say

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import Canvas

H = 3.05
BROWN, DARK = "#8A4B1F", "#4A2A14"


def cinnamon(c, x, y):
    """A stick: a piece of bark that is rolled from both sides."""
    c.polygon([(x - 1.05, y - 0.3), (x + 0.75, y - 0.3), (x + 0.75, y + 0.36), (x - 1.05, y + 0.36)], fill=tint(BROWN, 0.3), color=None)
    for v in (-0.3, 0.36):
        c.segment((x - 1.05, y + v), (x + 0.75, y + v), color=DARK, width=0.9)
    c.segment((x - 1.05, y - 0.3), (x - 1.05, y + 0.36), color=DARK, width=0.9)
    for v, a, b in ((0.22, -0.9, 0.2), (0.12, -0.5, 0.45), (-0.08, -0.95, -0.1), (-0.18, -0.4, 0.4)):
        c.segment((x + a, y + v), (x + b, y + v), color=tint(DARK, 0.4), width=0.5)
    c.circle((x + 0.75, y + 0.03), 0.33, color=DARK, width=0.9, fill=tint(BROWN, 0.75))
    for s in (1, -1):
        t = np.linspace(0, 3.2 * math.pi, 60)
        r = 0.165 * (1 - t / (3.6 * math.pi))
        c.path([(x + 0.75 + r[k] * math.cos(v + math.pi / 2), y + 0.03 + s * (0.165 - 0.165 + 0.155) + s * r[k] * math.sin(v + math.pi / 2)) for k, v in enumerate(t)], color=BROWN, width=1.1)


def vanilla(c, x, y):
    t = np.linspace(-1.1, 1.1, 40)
    mid = [(x + v, y + 0.3 * math.sin(1.3 * v)) for v in t]
    c.path(mid, color=DARK, width=7.5)
    c.circle(mid[0], 0.13, color=None, fill=DARK)
    c.path(mid[2:-2], color=tint(DARK, 0.35), width=0.8)
    a = mid[-1]
    c.path([a, (a[0] + 0.14, a[1] + 0.16), (a[0] + 0.12, a[1] + 0.32)], color=DARK, width=2.2)


def marzipan(c, x, y):
    top = [(x - 0.95, y + 0.1), (x - 0.55, y + 0.5), (x + 0.95, y + 0.5), (x + 0.55, y + 0.1)]
    c.polygon(top, fill="#F7E7C3", color=DARK, width=0.8)
    c.polygon([(x - 0.95, y + 0.1), (x + 0.55, y + 0.1), (x + 0.55, y - 0.5), (x - 0.95, y - 0.5)], fill="#EFD9A7", color=DARK, width=0.8)
    c.polygon([(x + 0.55, y + 0.1), (x + 0.95, y + 0.5), (x + 0.95, y - 0.1), (x + 0.55, y - 0.5)], fill="#DDBF84", color=DARK, width=0.8)
    t = np.linspace(0, 2 * math.pi, 40)
    c.path([(x + 0.32 * math.cos(v), y + 0.3 + 0.11 * math.sin(v) * (1.15 - 0.5 * math.cos(v))) for v in t], closed=True, color=DARK, width=0.7, fill=tint(BROWN, 0.2))


def cucumber(c, x, y):
    c.circle((x, y), 0.72, color="#2F6B2A", width=2.2, fill="#CFE8B6")
    c.circle((x, y), 0.46, color="#A9CF8A", width=0.8, fill="#E3F2CF")
    for k in range(9):
        a = 2 * math.pi * k / 9
        p = np.array([x + 0.33 * math.cos(a), y + 0.33 * math.sin(a)])
        u = np.array([math.cos(a), math.sin(a)])
        n = np.array([-u[1], u[0]])
        c.path([p + 0.1 * math.cos(v) * u + 0.045 * math.sin(v) * n for v in np.linspace(0, 2 * math.pi, 20)], closed=True, color="#8DB36B", width=0.5, fill="white")


CELLS = ((0.05, 6.0, cinnamon, "cinnamon", "cinnamaldehyde", "cinnamaldehyde", (1, 2), 0.52),
         (6.8, 6.0, vanilla, "vanilla", "vanillin", "vanillin", (6, 7), 0.56),
         (0.05, 2.05, marzipan, "marzipan", "benzaldehyde", "benzaldehyde", (1, 2), 0.6),
         (6.8, 2.05, cucumber, "cucumber", "nona-2-6-dienal", "nona-2,6-dienal", (1, 2), 0.46))


@figure("o2-01-opening-four-smells", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four fields. A stick of cinnamon beside the skeleton of cinnamaldehyde, a bean of vanilla beside vanillin, a piece of marzipan beside benzaldehyde, "
            "and a slice of cucumber beside nona-2,6-dienal. In each skeleton a shaded box marks a carbon atom and an oxygen atom with a double bond.")
def opening(c):
    page(c, FULL, H)
    for x, y, food, name, record, words, (p, q), bond in CELLS:
        c.rounded_rect(x, y - 1.9, x + 6.6, y + 1.65, 0.15, color="light", width=0.8, fill="white")
        food(c, x + 1.35, y + 0.15)
        say(c, x + 1.35, y - 1.5, name)
        m = molecules.structure(f"structures/{record}.yaml")
        d = middle(Canvas(), m, x + 4.65, y + 0.15, bond)
        box(c, d.atom(p), d.atom(q))
        middle(c, m, x + 4.65, y + 0.15, bond)
        say(c, x + 4.65, y - 1.5, words, "mutedtext")
