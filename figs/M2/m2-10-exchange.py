"""M2 Chapter 10, Section 10.4: ions that change places with others, the edge that follows, and the rules of size and charge."""

from _m2_10 import *
from chb.figlib import WIDE

NACL, KCL = MIXED["NaCl-KCl"][0][1], MIXED["NaCl-KCl"][-1][1]
ORDER = [(3, 3), (0, 4), (4, 0), (1, 1), (5, 5), (2, 4), (1, 3), (5, 1), (2, 0), (0, 0), (4, 4), (3, 1), (0, 2), (3, 5), (5, 3), (2, 2), (1, 5), (4, 2)]


@figure("m2-10-ion-by-ion", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three layers with 36 ions each. The first has 18 sodium ions, the second 9 sodium and 9 potassium ions at random places, the third 18 potassium ions. The layers get wider: edges of 564, 596 and 629 picometres by a straight line.")
def by_ion(c):
    page(c, FULL, 2.5)
    for k, n in enumerate((0, 9, 18)):
        a = NACL + (KCL - NACL) * n / 18
        s = 0.64 * a / KCL
        m = 2.4 + 4.45 * k
        layer(c, m - 2.5 * s, 3.65 - 2.5 * s, 6, 6, s, faults=dict.fromkeys(ORDER[:n], "K+"))
        words(c, m, 1.2, ("no potassium", "9 K, 9 Na", "all potassium")[k])
        words(c, m, 0.65, f"edge {a:.0f} pm", colour="mutedtext")


@figure("m2-10-edge-follows-mixture", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Left, edges of mixed crystals against the share of the larger ion. The points of sodium and potassium chloride go from 564 to 629 picometres and lie a little above the straight line. The points of potassium and rubidium chloride go from 629 to 658 and lie on the line. Right, the distance above the line: up to 2.6 picometres for the first row, 0.4 for the second.")
def follows(c):
    page(c, FULL, 2.8)
    p = plot(c, 1.45, 1.3, 5.0, 4.95, (0, 1), (555, 665), (0, 0.5, 1), (560, 580, 600, 620, 640, 660), "share of the larger ion", "edge in pm", xwords=["0", "0.5", "1"])
    q = plot(c, 8.45, 1.3, 4.6, 4.95, (0, 1), (0, 3.2), (0, 0.5, 1), (0, 1, 2, 3), "share of the larger ion", "above the line, in pm", xwords=["0", "0.5", "1"])
    for name, ink in (("NaCl-KCl", TEAL), ("KCl-RbCl", AMBER)):
        pts = sorted(MIXED[name])
        a, b = pts[0][1], pts[-1][1]
        curve(c, p, lambda x, a=a, b=b: a + (b - a) * x, 0, 1, ink, 1.3)
        for x, e in pts:
            dot(c, p(x, e), ink, 0.1)
            dot(c, q(x, e - a - (b - a) * x), ink, 0.1)
    words(c, *p(0.52, 576), "Na and K", "right", TEAL)
    words(c, *p(0.05, 652), "K and Rb", "right", AMBER)
    words(c, *q(0.34, 2.95), "Na and K", "right", TEAL)
    words(c, *q(0.42, 0.62), "K and Rb", "right", AMBER)


PAIRS = (("K", "Rb", 138, 152, "+", "+", "mixes, and the edge follows the line", RIGHT), ("Mg", "Fe", 72, 78, "2+", "2+", "mixes in each share, in olivine", RIGHT), ("Na", "K", 102, 138, "+", "+", "mixes, but the edge leaves the line", AMBER),
         ("Na", "Ca", 102, 100, "+", "2+", "a sodium place is empty", AMBER), ("Zr", "Y", 72, 90, "4+", "3+", "an oxygen place is empty", AMBER), ("Ni", "Li", 69, 76, "2+", "+", "a nickel ion gets one charge more", AMBER))


@figure("m2-10-who-can-replace-whom", size=(FULL, 3.05), aspect="auto", kind="drawing",
        alt="Six pairs of positive ions as circles to scale with radius and charge. Potassium 138 and rubidium 152, magnesium 72 and iron 78: same charge, near in size, they mix. Sodium 102 and potassium 138: same charge, far apart in size, they mix, but the edge leaves the straight line. Sodium and calcium, zirconium and yttrium, nickel and lithium have different charges, and something must make up for it.")
def whom(c):
    page(c, FULL, 3.05)
    top = 7.35
    for x, t in ((1.55, "at home"), (4.05, "guest"), (6.3, "size")):
        words(c, x, top, t, colour="mutedtext")
    words(c, 7.65, top, "result", "right", "mutedtext")
    c.segment((0.35, top - 0.35), (13.1, top - 0.35), color="ink", width=0.9)
    for k, (a, b, r, q, u, v, text, ink) in enumerate(PAIRS):
        y = top - 0.95 - 1.08 * k
        for x, n, w, h, col in ((1.0, a, r, u, POS), (3.5, b, q, v, OTHER)):
            c.circle((x, y), 0.0029 * w, fill=tint(col, 0.6), color=col, width=1.0)
            words(c, x + 0.6, y, f"$\\mathrm{{{n}^{{{h}}}}}$", "right")
        words(c, 6.3, y, f"{100 * (q - r) / r:+.0f}\\%".replace("-", "$-$"))
        words(c, 7.65, y, text, "right", ink)
        if k < 5:
            c.segment((0.35, y - 0.54), (13.1, y - 0.54), color="#D5D9DE", width=0.6)


@figure("m2-10-check-composition", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A straight line from 500 picometres for pure AX to 560 picometres for pure BX. A broken line at the height of 545 picometres stands for a measured mixed crystal.")
def check(c):
    page(c, WIDE, 2.4)
    at = plot(c, 1.6, 1.25, 7.0, 3.85, (0, 1), (490, 570), (0, 0.25, 0.5, 0.75, 1), (500, 520, 540, 560), "share of B", "edge in pm", xwords=["0", "0.25", "0.5", "0.75", "1"])
    curve(c, at, lambda x: 500 + 60 * x, 0, 1, TEAL, 2.0)
    c.segment(at(0, 545), at(1, 545), color=AMBER, width=1.4, dash="dashed")
    words(c, 8.75, at(0, 545)[1], "measured", "right", AMBER)
    dot(c, at(0, 500), TEAL, 0.12, True)
    dot(c, at(1, 560), TEAL, 0.12, True)


@figure("m2-10-problem-mixed-crystal", size=(WIDE, 2.45), aspect="auto", kind="graph",
        alt="Edge against the share of rubidium. Two filled points at the ends: 628.8 picometres for potassium chloride and 657.9 picometres for rubidium chloride. A broken line at 649.6 picometres stands for a mixed crystal.")
def problem(c):
    page(c, WIDE, 2.45)
    at = plot(c, 1.6, 1.25, 7.0, 3.95, (0, 1), (625, 662), (0, 0.2, 0.4, 0.6, 0.8, 1), (630, 640, 650, 660), "share of rubidium", "edge in pm")
    a, b = MIXED["KCl-RbCl"][0][1], MIXED["KCl-RbCl"][-1][1]
    curve(c, at, lambda x: a + (b - a) * x, 0, 1, TEAL, 1.6)
    dot(c, at(0, a), "ink")
    dot(c, at(1, b), "ink")
    c.segment(at(0, 649.6), at(1, 649.6), color=AMBER, width=1.4, dash="dashed")
    words(c, 8.75, at(0, 649.6)[1], "649.6 pm", "right", AMBER)


@figure("m2-10-lab-layer-of-36", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A printed layer of 36 ions with 18 sodium and 18 chloride ions. Columns have the numbers 1 to 6 below, rows the numbers 1 to 6 at the left. At the right four empty lines for the count: ions with two charges, crossed out, sum of the charges, ions in the layer.")
def lab(c):
    page(c, FULL, 3.2)
    s = 1.13
    at = layer(c, 1.6, 1.55, 6, 6, s)
    for k in range(6):
        words(c, at(k, 0)[0], 0.5, str(k + 1), colour="mutedtext")
        words(c, 0.5, at(0, k)[1], str(k + 1), colour="mutedtext")
    for k, t in enumerate(("2+ on a sodium place", "sodium crossed out", "sum of the charges", "ions in the layer")):
        y = 6.6 - 1.45 * k
        words(c, 8.9, y, t, "right")
        c.segment((8.9, y - 0.75), (13.0, y - 0.75), color="#9CA3AF", width=0.8)
