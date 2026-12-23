"""I1, Chapter 2, Section 3: the sum of all pulls and pushes on one ion, over balls and over neutral cubes."""

import itertools
import math

from _i1_02 import CUBE, MARK, PULL, PUSH, cube, cut, ion, page, shells, solid, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

SHELLS = shells(10)
LIMIT = 1.7476
ALL = list(itertools.product(range(-2, 3), repeat=3))


@figure("i1-02-shells-around-an-ion", size=(FULL, 2.2), kind="crystal",
        alt="Five drawings of one sodium ion with one shell of ions around it. Six chloride ions at the distance 1, share plus "
            "6. Twelve sodium ions at the root of 2, minus 8.49. Eight chloride ions at the root of 3, plus 4.62. Six sodium "
            "ions at 2, minus 3. Twenty-four chloride ions at the root of 5, plus 10.73.")
def shells_around(c):
    page(c, FULL, 2.2)
    want = ((6, "+6"), (12, "-8.49"), (8, "+4.62"), (6, "-3"), (24, "+10.73"))
    for i, (n, share) in enumerate(want):
        q = i + 1
        x, y = 1.36 + 2.69 * i, 3.5
        near = [p for p in ALL if sum(a * a for a in p) == q]
        assert len(near) == n and round((1 if q % 2 else -1) * n / math.sqrt(q), 2) == float(share)
        s, charge, r = ("Cl", -1, 0.2) if q % 2 else ("Na", 1, 0.15)
        balls = [((0, 0, 0), "Na", 1, 0.2, False, "mark")] + [(p, s, charge, r, False, "mark") for p in near]
        solid(c, (x, y), 0.5, balls, [((0, 0, 0), p, PULL if q % 2 else PUSH, 0.8) for p in near], turn=20, tilt=16)
        root = "1" if q == 1 else r"\sqrt4 = 2" if q == 4 else rf"\sqrt{q}"
        c.label((x, 1.55), rf"{n}\text{{ ions}}", pos="center", size="footnotesize")
        c.label((x, 1.02), rf"\text{{at }}{root}", pos="center", size="footnotesize")
        c.label((x, 0.42), share, pos="center", color=PULL if q % 2 else PUSH)


@figure("i1-02-sum-that-jumps", size=(FULL, 2.2), kind="graph",
        alt="A line that jumps up and down without end. The sum over a ball of whole ions, for balls with a radius from 1 to 10 "
            "times the shortest distance, runs between about minus 10 and plus 13. A dashed line stands at 1.7476.")
def sum_that_jumps(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0, 10), (-15, 15), box=(0.95, 0.65, 12.4, 5.1))
    f.axes("R/r_0", "", "", "", xticks=range(0, 11, 2), yticks=(-15, -10, -5, 0, 5, 10, 15))
    pts, last = [], None
    for r, _, _, total in SHELLS:
        if last is not None:
            pts.append(f(r, last))
        pts.append(f(r, total))
        last = total
    values = [t for *_, t in SHELLS]
    assert [round(v, 2) for v in values[:3]] == [6.0, -2.49, 2.13] and -10.5 < min(values) < -10 and 12.9 < max(values) < 13.1
    c.path(pts, color=PUSH, width=0.9)
    c.segment(f(0, LIMIT), f(10, LIMIT), color=MARK, width=1.2, dash="dashed")
    c.text(f(0, 15) + (0.12, 0.25), "sum over a ball", pos="right", gap=0, size="footnotesize")


@figure("i1-02-neutral-cubes", size=(FULL, 2.55), panels=2, kind="crystal",
        alt="The middle layer of two cubes cut from rock salt, both around one sodium ion. In the small one the ions on the "
            "sides are cut in half and those at the corners to one quarter. The larger one reaches one step further, again "
            "with cut ions on its border. The parts outside are dashed outlines.")
def neutral_cubes(*panels):
    r = {"Na": 0.3, "Cl": 0.46}
    for n, c in zip((1, 2), panels, strict=True):
        c.view(-2.95, 2.95, -2.75, 2.75)
        for x, y in itertools.product(range(-n, n + 1), repeat=2):
            s = "Cl" if (x + y) % 2 else "Na"
            cut(c, x, y, r[s], (-n, -n, n, n), el.colour(s), pale=0.0 if (x, y) == (0, 0) else 0.3)
        c.polygon([(-n, -n), (n, -n), (n, n), (-n, n)], fill="none", color=MARK, width=1.5)
        c.label((0, 0), "+", pos="center", size="footnotesize")
    a, b = panels
    a.segment((1.1, 0.15), (1.6, 0.6), width=0.5)
    a.label((1.6, 0.6), r"\tfrac12", pos="above right", gap=1)
    a.segment((1.05, 1.05), (1.45, 1.6), width=0.5)
    a.label((1.45, 1.6), r"\tfrac14", pos="above right", gap=1)
    a.caption, b.caption = "one step to each side", "two steps to each side"


@figure("i1-02-sum-that-settles", size=(FULL, 2.4), kind="graph",
        alt="The sum in neutral cubes against the steps to each side: 1.4560, 1.7518, 1.7470, 1.7477, 1.7475, then a level line at "
            "1.7476. A small frame with a scale a hundred times finer shows the points from the third on, which still move "
            "a little up and down around the line.")
def sum_that_settles(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 10), (1.4, 1.8), box=(1.15, 0.65, 7.6, 5.55))
    f.axes("n", "", "", "", xticks=range(0, 11, 2), yticks=(1.4, 1.5, 1.6, 1.7, 1.8), yticklabels=["1.4", "1.5", "1.6", "1.7", "1.8"])
    c.segment(f(0, LIMIT), f(10, LIMIT), color="muted", width=0.8, dash="dashed")
    c.path([f(*p) for p in CUBE.items()], color=MARK, width=1.1)
    for p in CUBE.items():
        c.point(f(*p), r=2.2, color=MARK)
    c.label(f(1, CUBE[1]), "1.4560", pos="right", gap=6, size="footnotesize")
    c.label(f(2, CUBE[2]), "1.7518", pos="above", gap=4, size="footnotesize")
    tall = 0.002 * 100 * f.ky                                   # one hundred times finer
    g = ph.Frame(c, (2.5, 10), (1.7465, 1.7485), box=(9.3, 1.9, 12.9, 1.9 + tall))
    assert abs(g.ky / f.ky - 100) < 1e-6
    c.polygon([g(2.5, 1.7465), g(10, 1.7465), g(10, 1.7485), g(2.5, 1.7485)], fill="none", color="muted", width=0.8)
    c.segment(g(2.5, LIMIT), g(10, LIMIT), color="muted", width=0.8, dash="dashed")
    for y in (1.7465, 1.7475, 1.7485):
        c.tick(g(2.5, y), (1, 0))
        c.label(g(2.5, y), f"{y:.4f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    for n in (4, 6, 8, 10):
        c.tick(g(n, 1.7465), (0, 1))
        c.label(g(n, 1.7465), str(n), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([g(n, CUBE[n]) for n in range(3, 11)], color=MARK, width=1.1)
    for n in range(3, 11):
        c.point(g(n, CUBE[n]), r=2.0, color=MARK)
    c.text((11.1, 1.9 + tall + 0.3), "a hundred times finer", size="footnotesize")


@figure("i1-02-three-patterns-three-numbers", size=(FULL, 2.5), panels=3, kind="crystal",
        alt="Three crystal cells. Rock salt: sodium and chloride ions in turn along each edge, with the six neighbours of the ion "
            "in the middle joined to it, 1.7476. Caesium chloride: chloride ions at the corners and a caesium ion in the "
            "middle, 1.7627. Fluorite: calcium ions at the corners and the middles of the faces, eight fluoride ions inside, "
            "2.5194.")
def three_patterns(*panels):
    words = ((r"\mathrm{NaCl}\quad 1.7476", "6 and 6"), (r"\mathrm{CsCl}\quad 1.7627", "8 and 8"), (r"\mathrm{CaF_2}\quad 2.5194", "8 and 4"))
    unit = [p for p in itertools.product((-1, 1), repeat=3)]
    edges = [(p, q) for p, q in itertools.combinations(unit, 2) if sum(a != b for a, b in zip(p, q, strict=True)) == 1]
    for i, c in enumerate(panels):
        c.view(-1.75, 1.75, -2.25, 1.75)
        lines = [(p, q, "muted", 0.7) for p, q in edges]
        if i == 0:
            balls = [(p, "Cl" if sum(p) % 2 else "Na", 1, 0.23 if sum(p) % 2 else 0.17, False, "mark")
                     for p in itertools.product((-1, 0, 1), repeat=3)]
            near = [p for p in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, p)) == 1]
            lines += [((0, 0, 0), p, PULL, 1.8) for p in near]
            count = 6
        elif i == 1:
            balls = [(p, "Cl", -1, 0.27, False, "mark") for p in unit] + [((0, 0, 0), "Cs", 0, 0.3, False, "symbol")]
            near = unit
            lines += [(tuple(0.3 * a for a in p), p, PULL, 1.8) for p in unit]
            count = 8
        else:
            ca = unit + [p for p in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, p)) == 1]
            fl = [tuple(a / 2 for a in p) for p in unit]
            balls = [(p, "Ca", 2, 0.19, False, "mark") for p in ca] + [(p, "F", -1, 0.19, False, "mark") for p in fl]
            one = (0.5, 0.5, 0.5)                               # the four neighbours of one fluoride ion
            near = [p for p in ca if abs(sum((a - b) ** 2 for a, b in zip(p, one, strict=True)) - 0.75) < 1e-9]
            lines += [(one, p, PULL, 1.8) for p in near]
            count = 4
        assert len(near) == count
        solid(c, (0, 0), 0.92, balls, lines, turn=22, tilt=15)
        c.label((0, -1.62), words[i][0], pos="center")
        c.text((0, -2.02), words[i][1], size="footnotesize")
        c.caption = ("rock salt", "caesium chloride", "fluorite")[i]


@figure("i1-02-caesium-trap", size=(FULL, 2.2), kind="graph",
        alt="The sum in neutral cubes for caesium chloride, against the size of the cube. The points jump between two level "
            "lines, one for cubes with a wall of chloride and one for cubes with a wall of caesium. The mean of the two is "
            "1.763.")
def caesium_trap(c):
    page(c, FULL, 2.2)
    run = {n: cube("CsCl", n) for n in range(1, 15)}
    odd, even = run[13], run[14]
    assert abs((odd + even) / 2 - 1.7627) < 0.004, (odd, even)
    f = ph.Frame(c, (0, 14), (0, 3.5), box=(0.95, 0.65, 9.6, 5.0))
    f.axes("m", "", "", "", xticks=range(0, 15, 2), yticks=(0, 1, 2, 3))
    c.path([f(*p) for p in run.items()], color="muted", width=0.8)
    for n, v in run.items():
        c.point(f(n, v), r=2.6, color=el.word_colour("Cl") if n % 2 else "ink", hollow=n % 2 == 0)
    c.segment(f(0, 1.7627), f(14, 1.7627), color=MARK, width=1.2, dash="dashed")
    for v, words in ((odd, "wall of chloride"), (even, "wall of caesium"), (1.7627, "the mean, 1.763")):
        c.text(f(14, v) + (0.35, 0), words, pos="right", gap=0, size="footnotesize", color=MARK if v == 1.7627 else "ink")
    c.text(f(0, 3.5) + (0.12, 0.22), "sum in a neutral cube", pos="right", gap=0, size="footnotesize")


@figure("i1-02-check-line-of-ions", size=(FULL, 0.95), kind="drawing",
        alt="A row of eleven ions with charges plus and minus in turn. A bracket goes from the third ion on the left of the "
            "middle to the third ion on its right, and it cuts these two ions in half.")
def check_line(c):
    page(c, FULL, 0.95)
    assert round(2 * (1 - 1 / 2 + 1 / 6), 3) == 1.333
    x0, d, y = 6.73, 1.13, 1.0
    for k in range(-5, 6):
        s = "Cl" if k % 2 else "Na"
        r = 0.46 if k % 2 else 0.36
        x = x0 + d * k
        if abs(k) == 3:
            box = (x0 - 3 * d, y - 1, x0 + 3 * d, y + 1)
            cut(c, x, y, r, box, el.colour(s), pale=0.15)
        elif abs(k) > 3:
            c.circle((x, y), r, fill=tint(el.colour(s), 0.75), color="muted", width=0.6)
            c.label((x, y), "-" if k % 2 else "+", pos="center", color="mutedtext")
        else:
            ion(c, x, y, s, r)
    for s in (-1, 1):
        x = x0 + s * 3 * d
        c.path([(x - s * 0.18, y + 0.95), (x, y + 0.95), (x, y - 0.85), (x - s * 0.18, y - 0.85)], color=MARK, width=1.8)
    c.arrow((x0, 2.3), (x0, y + 0.42), width=1.2)
    c.text((x0 + 0.12, 2.0), "sum for this one", pos="right", gap=2, size="footnotesize")
