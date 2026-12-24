"""O2, Chapter 4, fig:gri-not-free. The short form, the bond, and the magnesium atom with four neighbours. A drawing by hand; the places are not measured."""

import numpy as np
from _o2 import page
from _o2_04 import GREY, field, say

from chb.figlib import FULL, elements, figure

H = 2.45
L = {"CH3": ("C", r"\mathrm{CH_3}"), "Mg": ("Mg", r"\mathrm{Mg}"), "Br": ("Br", r"\mathrm{Br}"), "O": ("O", r"\mathrm{O}")}


def put_letters(c, p, what):
    element, words = L[what]
    c.label(p, words, pos="center", color="ink" if element == "C" else elements.word_colour(element))


def bond(c, p, q, a=0.25, b=0.25, **kw):
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    c.segment(p + a * u, q - b * u, **{"color": "ink", "width": 1.1} | kw)


@figure("o2-04-not-a-free-carbanion", size=(FULL, H), kind="drawing",
        alt="Three fields. Left, the short form: CH3 with a lone pair and a minus, Mg with two plus, and Br with a minus, each apart. In the middle CH3, Mg and Br in one row with "
            "two bonds. Right the magnesium atom has four neighbours: CH3, Br, and the oxygen atoms of two ether molecules, joined by dashed lines.")
def three_drawings(c):
    page(c, FULL, H)
    for k, (title, below) in enumerate((("The short form", "helps with the arrows"), ("The usual formula", "shows the bond"), ("In an ether", "shows the neighbours of Mg"))):
        x = 0.1 + 4.46 * k
        field(c, x, 0.75, x + 4.32, 5.45)
        say(c, x + 2.16, 5.8, title)
        say(c, x + 2.16, 0.35, below, "mutedtext")
    y = 3.1
    put_letters(c, (0.95, y), "CH3")
    for s in (-0.06, 0.06):
        c.circle((0.55, y + s), 0.032, color="ink", fill="ink", width=0.2)
    c.label((1.33, y + 0.22), r"\scriptstyle -", pos="center")
    put_letters(c, (2.35, y), "Mg")
    c.label((2.75, y + 0.22), r"\scriptstyle 2+", pos="center")
    put_letters(c, (3.65, y), "Br")
    c.label((3.94, y + 0.22), r"\scriptstyle -", pos="center")
    p, m, b = (5.45, y), (6.75, y), (8.0, y)
    for q, what in ((p, "CH3"), (m, "Mg"), (b, "Br")):
        put_letters(c, q, what)
    bond(c, p, m, 0.36, 0.3)
    bond(c, m, b, 0.3, 0.25)
    m = np.array([11.15, 3.15])
    a, b, o1, o2 = m + (-1.05, 0.75), m + (1.05, 0.75), m + (-0.75, -0.95), m + (0.75, -0.95)
    put_letters(c, m, "Mg")
    put_letters(c, a, "CH3")
    put_letters(c, b, "Br")
    bond(c, m, a, 0.3, 0.33)
    bond(c, m, b, 0.3, 0.27)
    for o, s in ((o1, -1), (o2, 1)):
        put_letters(c, o, "O")
        bond(c, m, o, 0.27, 0.22, color=GREY, dash="dashed", width=1.0)
        bond(c, o, o + (s * 0.72, 0.12), 0.2, 0.0)
        bond(c, o, o + (s * 0.12, -0.72), 0.2, 0.0)
