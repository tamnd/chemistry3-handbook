"""M2, Chapter 6, opening and Section 6.1: a sum that jumps, one number for each pattern, two types at one distance."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_06 import GOLD, MADELUNG, MARK, MINUS, PLUS, R0, WRONG, C, ion, page, plot
from chb.figlib import FULL, WIDE, figure, tint
from chb.figlib import chem as ch


def shells(top):
    """The sum about one plus ion after each full shell: (distance in steps, sum)."""
    count, m = {}, int(math.sqrt(top)) + 1
    for i in range(-m, m + 1):
        for j in range(-m, m + 1):
            for k in range(-m, m + 1):
                q = i * i + j * j + k * k
                if 0 < q <= top:
                    count[q] = count.get(q, 0) + 1
    total, rows = 0.0, []
    for q in sorted(count):
        total -= (-1) ** q * count[q] / math.sqrt(q)
        rows.append((math.sqrt(q), total))
    return rows


@figure("m2-06-opening-a-sum-that-jumps", size=(FULL, 2.55), kind="graph",
        alt="The sum over the shells of salt against the distance of the shell, up to seven steps. It jumps between about minus 25 and "
            "plus 25 and the jumps do not become smaller. A green line stands at 1.7476.")
def opening(c):
    page(c, FULL, 2.55)
    f = plot(c, (0, 7), (-24, 24), (1.2, 0.95, 11.3, 5.9))
    f.axes(r"d/r_0", "", xticks=range(8), yticks=(-20, -10, 0, 10, 20), over=0.15)
    c.text((1.2, 6.2), "sum after this shell", pos="center")
    rows = shells(49)
    xs, ys = [], []
    for i, (d, s) in enumerate(rows):
        if i:
            xs.append(d)
            ys.append(ys[-1])
        xs.append(d)
        ys.append(s)
    f.curve((xs, ys), color=MINUS, width=0.9)
    for d, s in rows:
        c.point(f(d, s), color=MINUS, r=1.5)
    c.segment(f(0, 1.7476), f(7, 1.7476), color=MARK, width=1.4)
    c.text(f(7, 1.7476), "1.7476", pos="right", gap=4, color=MARK)


@figure("m2-06-three-views-holding", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three panels. A clear block with a flat step at its side. One plus ion with rings of neighbours, minus on the first ring and "
            "plus on the second. A list of the pull, the push, the clouds and the motion, with their signs.")
def views(a, b, s):
    ch.three_views(a, b, s, height=9)
    u, v = (1.5, 0.9), (0.0, 2.6)
    for x0, y0, w, h in ((1.5, 2.6, 3.4, 3.6), (4.9, 2.6, 2.2, 2.2)):
        a.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=tint(MINUS, 0.93), color="ink", width=0.8)
        a.polygon([(x0, y0 + h), (x0 + w, y0 + h), (x0 + w + u[0], y0 + h + u[1]), (x0 + u[0], y0 + h + u[1])], fill="white", color="ink", width=0.8)
    a.polygon([(7.1, 2.6), (7.1 + u[0], 2.6 + u[1]), (7.1 + u[0], 4.8 + u[1]), (7.1, 4.8)], fill=tint(MINUS, 0.8), color="ink", width=0.8)
    a.polygon([(4.9, 4.8), (4.9 + u[0], 4.8 + u[1]), (4.9 + u[0], 6.2 + u[1]), (4.9, 6.2)], fill=tint(MINUS, 0.8), color="ink", width=0.8)
    a.text((5, 1.3), "it splits flat")
    del v
    for i in range(-2, 3):
        for j in range(-2, 3):
            ion(b, (5 + 1.62 * i, 5.0 + 1.62 * j), (i + j) % 2 == 0, 0.68, mark=abs(i) + abs(j) < 3, faint=abs(i) + abs(j) > 2)
    b.circle((5, 5), 1.62, color=MINUS, width=1.0, dash="dashed")
    b.circle((5, 5), 1.62 * math.sqrt(2), color=PLUS, width=1.0, dash="dashed")
    b.text((5, 0.62), "pull, push, pull")
    for k, (words, sign, color) in enumerate((("pull", "-861", MINUS), ("push", "+108", WRONG), ("clouds", "-24", MARK), ("motion", "+6", PLUS))):
        y = 7.5 - 1.25 * k
        s.text((0.9, y), words, pos="right", gap=0, color=color)
        s.label((8.9, y), sign, pos="left", gap=0)
    s.segment((0.9, 2.95), (9.1, 2.95), width=0.6)
    s.label((8.9, 2.1), "-771", pos="left", gap=0)
    s.text((0.9, 2.1), "sum", pos="right", gap=0)
    s.text((5, 0.75), "kJ/mol")


@figure("m2-06-constants-side-by-side", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="The Madelung constant against the number of nearest neighbours. A pair has 1 with one neighbour, a chain 1.386 with two, a flat "
            "layer 1.616 and the pattern of zinc sulfide 1.638 with four, salt 1.748 with six, caesium chloride 1.763 with eight.")
def constants(c):
    f = plot(c, (0, 9), (0.8, 2.0), (0, 0, 8.6, 5.0))
    f.axes("", r"M_\mathrm{A}", xticks=range(10), yticks=(0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0), over=0.2)
    c.text((4.3, -1.0), "nearest neighbours of the other sign", pos="center")
    for x, y, words, pos in ((1, 1.0, "one pair", "right"), (2, 2 * math.log(2), "a chain", "right"), (4, 1.6155, "a flat layer", "below right"),
                             (4, MADELUNG["ZnS"], "zinc blende", "above left"), (6, MADELUNG["NaCl"], "NaCl", "above"), (8, MADELUNG["CsCl"], "CsCl", "above")):
        c.point(f(x, y), color=MARK, r=2.6)
        c.text(f(x, y), words, pos=pos, gap=5)


@figure("m2-06-same-distance-other-type", size=(WIDE, 2.75), aspect="auto", kind="graph",
        alt="The pull against the distance of the nearest ions for the NaCl type and the CsCl type. The two curves nearly touch. A dot for the "
            "NaCl type stands at 282 pm and minus 861; a dot for the CsCl type at 293 pm stands higher, at minus 836 kilojoules per mole.")
def same(c):
    f = plot(c, (276, 302), (-890, -800), (0, 0, 8.6, 5.0))
    f.axes("r", r"E_\mathrm{pull}", "pm", "kJ/mol", xticks=range(280, 301, 5), yticks=(-880, -860, -840, -820, -800), over=0.2)
    f.curve(lambda r: -MADELUNG["NaCl"] * C / r, 276, 300, color=MINUS)
    f.curve(lambda r: -MADELUNG["CsCl"] * C / r, 276.5, 300, color=PLUS)
    at = R0 * 1.04
    p, q = f(R0, -MADELUNG["NaCl"] * C / R0), f(at, -MADELUNG["CsCl"] * C / at)
    c.segment(p, (q[0], p[1]), color="muted", width=0.8, dash="dashed")
    c.arrow((q[0], p[1]), q, color=WRONG, width=1.0)
    c.point(p, color=MINUS, r=3)
    c.point(q, color=PLUS, r=3)
    c.text(p, "NaCl type", pos="above left", gap=5, color=MINUS)
    c.text(q, "CsCl type, 4\\% longer", pos="below right", gap=5, color=PLUS)


@figure("m2-06-check-which-gains", size=(FULL, 1.75), panels=2, share=False, kind="drawing",
        alt="Two cards. Type A has six neighbours at the distance r and the constant 1.748. Type B has eight neighbours at a distance that is two "
            "percent longer and the constant 1.763. Under the cards stands the question, whose pull is larger.")
def gains(a, b):
    for c, words, n, m, dist, turn in ((a, "type A", 6, "1.748", "r", 0), (b, "type B", 8, "1.763", r"1.02\,r", 22.5)):
        c.view(0, 6.4, 0, 4.0)
        c.rounded_rect(0.1, 0.1, 6.3, 3.9, 0.15, fill="white", color="ink", width=0.7)
        for k in range(n):
            t = math.radians(turn + 360 * k / n)
            p = (1.7 + 1.15 * math.cos(t), 2.0 + 1.15 * math.sin(t))
            c.segment((1.7, 2.0), p, color="muted", width=0.7)
            ion(c, p, False, 0.34, mark=False)
        ion(c, (1.7, 2.0), True, 0.42)
        c.text((3.4, 3.3), words, pos="right", gap=0, color=MARK)
        c.text((3.4, 2.45), f"{n} neighbours", pos="right", gap=0)
        c.label((3.4, 1.65), rf"M_\mathrm{{A}} = {m}", pos="right", gap=0)
        c.label((3.4, 0.85), rf"r_0 = {dist}", pos="right", gap=0)


@figure("m2-06-error-coulomb-is-all", size=(FULL, 2.3), panels=2, share=False, kind="drawing",
        alt="On the left one long bar with the words, the sum of the charges is the lattice energy, struck out. On the right the same bar with a "
            "push of 108 upwards, clouds of 24 downwards and a motion of 6 upwards beside it.")
def error(a, b):
    for c in (a, b):
        c.view(0, 6.4, 0, 5.4)
        c.segment((0.3, 4.4), (6.1, 4.4), width=0.8)
        c.polygon([(0.7, 4.4), (1.6, 4.4), (1.6, 0.6), (0.7, 0.6)], fill=tint(MINUS, 0.65), color=MINUS, width=0.8)
        c.label((1.15, 2.5), "-861", pos="center", size="footnotesize")
        c.text((1.15, 4.4), "pull", pos="above", gap=3, color=MINUS)
    a.text((4.0, 2.7), "pull of charges", pos="center")
    a.text((4.0, 2.0), "= lattice energy", pos="center")
    a.segment((2.4, 2.35), (5.6, 2.35), color=WRONG, width=1.2)
    k = 3.8 / 861
    y = 0.6
    for x, v, words, color, tag in ((2.1, 107.6, "push", WRONG, "+108"), (3.5, -24.3, "clouds", MARK, "-24"), (4.9, 6.0, "motion", PLUS, "+6")):
        b.polygon([(x, y), (x + 0.9, y), (x + 0.9, y + 4 * k * v), (x, y + 4 * k * v)], fill=tint(color, 0.65), color=color, width=0.8)
        b.text((x + 0.45, 4.4), words, pos="above", gap=3, color=color)
        b.label((x + 0.45, max(y, y + 4 * k * v)), tag, pos="above", gap=3, size="footnotesize")
        y += 4 * k * v
    b.text((4.0, 0.25), "drawn four times higher", pos="center", color="mutedtext", size="footnotesize")


@figure("m2-06-summary-holding", size=(FULL, 0.98), kind="drawing",
        alt="Six boxes in a chain: pattern, constant, distance, push, clouds, faces. Under each box stands what it gives.")
def summary(c):
    c.view(0, 13.46, 1.1, 3.5)
    steps = (("pattern", "geometry"), ("constant", "a fast sum"), ("distance", "the pull"), ("push", "the squeeze"), ("clouds", "a small pull"), ("faces", "a flat split"))
    for i, (a, b) in enumerate(steps):
        x = 0.05 + 2.24 * i
        c.rounded_rect(x, 2.1, x + 1.85, 3.3, 0.12, fill=tint(MARK if i < 5 else GOLD, 0.82), color="ink", width=0.7)
        c.text((x + 0.92, 2.7), a, pos="center")
        c.text((x + 0.92, 1.5), b, pos="center", color="mutedtext")
        if i < 5:
            c.arrow((x + 1.88, 2.7), (x + 2.21, 2.7), width=0.9)
