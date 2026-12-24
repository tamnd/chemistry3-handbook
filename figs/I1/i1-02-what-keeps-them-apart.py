"""I1, Chapter 2, Section 4: the push of the clouds, the valley of a crystal and the test on thirteen salts."""

import math

import numpy as np
from _i1_02 import CELL, MARK, PULL, PUSH, SIZE, lattice, page, say, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

NARROW = 0.9 * FULL
R0, A = CELL["NaCl"][0], CELL["NaCl"][1]                      # pm, and the bare pull at the bottom, kJ/mol
assert abs(R0 - 282.0) < 0.05 and abs(A - 861.0) < 0.2


def pull(r):
    return -A * R0 / r


def push(r, n=8):
    return A / n * (R0 / r) ** n


def curve(f, fun, r0, r1, top=None, low=None, count=400):
    """The points of a function inside the frame."""
    pts = [(r, fun(r)) for r in np.linspace(r0, r1, count)]
    return [f(r, y) for r, y in pts if (top is None or y <= top) and (low is None or y >= low)]


@figure("i1-02-two-clouds-meet", size=(FULL, 1.95), panels=3, kind="drawing",
        alt="A sodium ion and a chloride ion at three distances. Far apart, two short arrows pull them together. Where the "
            "clouds touch, the arrows of the pull and of the push are equally long. Closer still, the clouds share a dark "
            "lens, and the arrows of the push are nearly twice as long as those of the pull.")
def two_clouds_meet(*panels):
    k = 0.0062
    a, b = k * SIZE["Na"], k * SIZE["Cl"]
    for c, q, words in zip(panels, (1.5, 1.0, 0.92), ("far apart", "at rest in the crystal", "too close"), strict=True):
        c.view(-2.55, 2.55, -2.35, 1.35)
        d = k * q * R0
        x = -(a + d + b) / 2 + a                                # the pair stands in the middle
        y = x + d
        for at, r, s in ((x, a, "Na"), (y, b, "Cl")):
            for i in range(9):
                c.circle((at, 0.1), r * (1 - i / 10), fill=tint(el.colour(s), 0.78 - 0.085 * i), color="none", width=0)
            c.circle((at, 0.1), r, fill="none", color="ink", width=0.8)
        if d < a + b - 1e-6:                                   # the part that both clouds share
            u = (d * d + a * a - b * b) / (2 * d)
            h = math.sqrt(a * a - u * u)
            t, v = math.atan2(h, u), math.atan2(h, d - u)
            lens = [(x + a * math.cos(w), 0.1 + a * math.sin(w)) for w in np.linspace(-t, t, 40)]
            lens += [(y - b * math.cos(w), 0.1 + b * math.sin(w)) for w in np.linspace(v, -v, 40)]
            c.polygon(lens, fill=PUSH, color=PUSH, width=0.5)
        for at, s in ((x, "+"), (y, "-")):
            c.label((at, 0.1), s, pos="center", color="white" if s == "-" else "ink")
        f, g = 0.62 / q ** 2, 0.62 / q ** 9                     # both slopes at this distance, equal at the bottom
        for s, at in ((-1, x - 0.1), (1, y + 0.1)):
            foot = s * 0.42
            c.arrow((foot + s * f, -1.42), (foot, -1.42), color=PULL, width=2.2)
            if g > 0.1:
                c.arrow((foot, -1.81), (foot + s * g, -1.81), color=PUSH, width=2.2)
        c.text((0, -1.42), "pull", color=PULL, size="footnotesize")
        if g > 0.1:
            c.text((0, -1.83), "push", color=PUSH, size="footnotesize")
        c.caption = words


@figure("i1-02-pull-and-push", size=(FULL, 3.0), kind="energy-profile",
        alt="Energy against the distance of the neighbours. The pull falls to the left without end. The push rises steeply on "
            "the left. Their sum has a valley at 282.0 pm with the depth minus 753. At this distance the pull is minus 861 "
            "and the push plus 108.")
def pull_and_push(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (200, 700), (-1200, 500), box=(1.5, 0.95, 13.1, 7.35))
    f.axes("r", "E", "pm", "kJ/mol", xticks=(200, 300, 400, 500, 600, 700), yticks=(-1000, -500, 0, 500))
    c.segment(f(200, 0), f(700, 0), color="muted", width=0.8)
    c.segment(f(R0, -1200), f(R0, push(R0)), color="muted", width=0.8, dash="dashed")
    c.path(curve(f, pull, 201.5, 700, low=-1200), color=PULL, width=1.6, dash="dashed")
    c.path(curve(f, push, 200, 700, top=500), color=PUSH, width=1.6, dash="dashdotted")
    c.path(curve(f, lambda r: pull(r) + push(r), 200, 700, top=500), color=MARK, width=2.6)
    low = pull(R0) + push(R0)
    c.point(f(R0, low), r=3.2, color=MARK)
    c.point(f(R0, pull(R0)), r=2.6, color=PULL)
    c.point(f(R0, push(R0)), r=2.6, color=PUSH)
    c.label(f(R0, push(R0)), "+" + say(push(R0), 108, 0, 0.6), pos="above right", gap=4, color=PUSH, size="footnotesize")
    c.label(f(R0, pull(R0)), "-" + say(pull(R0), 861, 0, 0.6), pos="below right", gap=4, color=PULL, size="footnotesize")
    c.label(f(R0, low) + (-0.12, 0.0), "-" + say(low, 753, 0, 0.6), pos="above right", gap=9, color=MARK, size="footnotesize")
    c.text(f(410, push(410)), "the push", pos="above", gap=5, color=PUSH, size="footnotesize")
    c.text(f(510, -350), "the sum", pos="above left", gap=4, color=MARK, size="footnotesize")
    c.text(f(480, pull(480)), "the pull", pos="below right", gap=5, color=PULL, size="footnotesize")
    c.label(f(R0, -1200) + (0.1, 0.22), r"282.0\ \mathrm{pm}", pos="right", gap=2, size="footnotesize")


@figure("i1-02-exponent-makes-the-wall", size=(NARROW, 2.5), kind="energy-profile",
        alt="Three valleys with the bottom at 282.0 pm. With the exponent 5 the bottom lies at minus 689, with 8 at minus 753 "
            "and with 12 at minus 789. The larger the exponent, the steeper the wall on the left.")
def exponent_makes_the_wall(c):
    page(c, NARROW, 2.5)
    f = ph.Frame(c, (200, 500), (-850, -250), box=(1.5, 0.9, 11.6, 6.1))
    f.axes("r", "E", "pm", "kJ/mol", xticks=(200, 250, 300, 350, 400, 450, 500), yticks=(-800, -600, -400))
    c.segment(f(R0, -850), f(R0, -250), color="muted", width=0.8, dash="dashed")
    for n, low, colour, dash, width, side in ((5, 689, PULL, "dashed", 1.6, "above"), (8, 753, MARK, "solid", 2.4, "above"),
                                              (12, 789, PUSH, "dashdotted", 1.6, "below")):
        c.path(curve(f, lambda r, n=n: pull(r) + push(r, n), 200, 500, top=-250), color=colour, width=width, dash=dash)
        bottom = -A * (1 - 1 / n)
        c.point(f(R0, bottom), r=2.8, color=colour)
        c.label(f(R0, bottom), "-" + say(bottom, low, 0, 0.6), pos=f"{side} right", gap=5 if n == 8 else 3, color=colour, size="footnotesize")
    for y, n, colour in ((-285, 5, PULL), (-340, 8, MARK), (-395, 12, PUSH)):
        words = {5: "a soft push", 8: "salt", 12: "a hard push"}[n]
        c.segment(f(395, y), f(415, y), color=colour, width=2.4 if n == 8 else 1.6, dash={5: "dashed", 8: "solid", 12: "dashdotted"}[n])
        c.label(f(418, y), rf"n = {n},\ \text{{{words}}}", pos="right", gap=2, color=colour, size="footnotesize")


@figure("i1-02-squeeze-for-exponent", size=(FULL, 2.1), panels=3, kind="apparatus",
        alt="Three pictures. A crystal between two blocks with little pressure; a ray goes through it and makes two rings on a "
            "film. The same with great pressure: the ions stand closer and the rings are wider. Last, two curves of the "
            "distance against the pressure. With a soft push the distance falls more, with a hard push less.")
def squeeze_for_exponent(*panels):
    for c, d, words in zip(panels[:2], (0.44, 0.365), ("little pressure", "great pressure"), strict=True):
        c.view(-2.15, 2.15, -2.2, 2.0)
        x0, h = -0.75, 1.5 * d
        for s in (-1, 1):
            y = s * (h + 0.05)
            c.polygon([(x0 - 0.75, y), (x0 + 0.75, y), (x0 + 1.05, y + s * 0.5), (x0 - 1.05, y + s * 0.5)], fill="#C9D2DB", width=0.8)
            n = 1 if words.startswith("little") else 3
            for i in range(n):
                x = x0 + 0.5 * (i - (n - 1) / 2)
                c.arrow((x, y + s * 1.0), (x, y + s * 0.55), color=PUSH, width=2.0)
        ang = 0.30 * 0.44 / d                                    # a smaller distance bends the ray more
        for s in (-1, 1):
            c.segment((x0, 0), (1.72, s * 2.47 * ang), color=PULL, width=0.8, dash="dashed")
            c.segment((x0, 0), (1.72, s * 2.47 * ang * 1.42), color=PULL, width=0.8, dash="dashed")
        c.arrow((-2.1, 0), (x0 - 1.3 * d, 0), color=PULL, width=1.8)
        c.segment((x0, 0), (1.72, 0), color=PULL, width=1.1)
        for i in range(-1, 2):
            for j in range(-1, 2):
                s = "Cl" if (i + j) % 2 == 0 else "Na"
                c.circle((x0 + d * i, d * j), (0.56 if s == "Cl" else 0.36) * d, fill=el.colour(s), width=0.6)
        c.segment((1.8, -1.6), (1.8, 1.6), color="ink", width=3.0)
        for s in (-1, 1):
            for q in (1, 1.42):
                c.point((1.72, s * 2.47 * ang * q), r=2.6, color=PULL)
        c.text((1.8, -1.6), "film", pos="below", gap=3, size="footnotesize")
        c.caption = words
    c = panels[2]
    c.view(-2.15, 2.15, -2.2, 2.0)
    x0, y0, w, h = -1.6, -1.55, 3.4, 3.2
    c.arrow((x0, y0), (x0 + w + 0.2, y0), width=1.0)
    c.arrow((x0, y0), (x0, y0 + h + 0.2), width=1.0)
    c.text((x0 + w, y0), "pressure", pos="below left", gap=4, size="footnotesize")
    c.text((x0 + 0.1, y0 + h + 0.1), "distance", pos="right", gap=2, size="footnotesize")

    def press(q, n):
        return (n - 1) ** 0 * q ** -4 * (q ** -(n - 1) - 1)      # -dE/dV of the valley, in one common unit
    for n, colour, dash, words, side in ((5, PULL, "dashed", "soft push", "below left"), (12, PUSH, "solid", "hard push", "above")):
        pts = [(press(q, n), q) for q in np.linspace(1, 0.78, 300)]
        pts = [(x0 + w * p / 1.6, y0 + h * (0.85 - (1 - q) * 4.6)) for p, q in pts if p <= 1.6]
        c.path(pts, color=colour, width=2.0, dash=dash)
        c.text(pts[int(len(pts) * (0.72 if n == 5 else 0.75))], words, pos=side, gap=4, color=colour, size="footnotesize")
    c.caption = "what the rings tell"


SALTS = {"LiF": ("left", "Li"), "LiCl": ("left", "Li"), "NaF": ("left", "Na"), "NaCl": ("left", "Na"), "NaBr": ("left", "Na"),
         "NaI": ("left", "Na"), "KF": ("right", "K"), "KCl": ("right", "K"), "KBr": ("right", "K"), "KI": ("right", "K"),
         "RbCl": ("left", "Rb"), "RbBr": ("left", "Rb"), "RbI": ("left", "Rb")}


@figure("i1-02-ladder-against-balls", size=(NARROW, 3.1), kind="graph",
        alt="Thirteen points, one for each salt, from rubidium iodide at 601 and 627 to lithium fluoride at 1005 and 1046 "
            "kJ/mol. They stand in a row a little above the thin line on which the estimate and the ladder would be equal.")
def ladder_against_balls(c):
    page(c, NARROW, 3.1)
    f = ph.Frame(c, (550, 1100), (550, 1100), box=(1.6, 0.95, 11.7, 7.6))
    f.axes(r"\text{estimate}", r"\text{ladder}", "kJ/mol", "kJ/mol", xticks=range(600, 1101, 100), yticks=range(600, 1101, 100))
    c.segment(f(550, 550), f(1100, 1100), color="muted", width=0.8)
    marks = {"Li": (PULL, False), "Na": (MARK, False), "K": (PUSH, False), "Rb": ("ink", True)}
    assert len(SALTS) == 13
    away = {"KF": (815, 782), "KCl": (712, 680), "KBr": (680, 646), "KI": (643, 607), "NaI": (662, 738), "RbCl": (622, 722)}
    for s, (side, metal) in sorted(SALTS.items(), key=lambda t: t[1][1] != "Rb"):   # the open rings lie under the points
        x, y = CELL[s][2], lattice(s)
        assert 0.03 < 1 - x / y < 0.063, (s, x, y)
        colour, hollow = marks[metal]
        c.point(f(x, y), r=3.6 if hollow else 2.6, color=colour, hollow=hollow)
        if s in away:
            c.segment(f(x, y), f(*away[s]), color=colour, width=0.5)
            c.label(f(*away[s]), rf"\mathrm{{{s}}}", pos=side if side == "right" else "above left", gap=1, size="footnotesize", color=colour)
        else:
            c.label(f(x, y), rf"\mathrm{{{s}}}", pos="above left", gap=2, size="footnotesize", color=colour)
    c.text(f(1060, 1060), "equal", pos="below right", gap=2, size="footnotesize", color="mutedtext")


@figure("i1-02-check-slope-zero", size=(0.8 * FULL, 1.9), kind="energy-profile",
        alt="A valley with four marked points. A high on the steep wall on the left, B at the bottom, C on the slope to the "
            "right of it, D far on the right, where the curve is nearly level.")
def check_slope_zero(c):
    w = 0.8 * FULL
    page(c, w, 1.9)
    f = ph.Frame(c, (200, 800), (-850, 0), box=(0.75, 0.5, 10.4, 4.5))
    c.arrow(f(200, -850), f(812, -850), width=1.0)
    c.arrow(f(200, -850), f(200, 20), width=1.0)
    c.label(f(800, -850), "r", pos="below", gap=4)
    c.label(f(200, 0), "E", pos="left", gap=4)

    def total(r):
        return pull(r) + push(r)
    c.path(curve(f, total, 200, 800, top=-60), color=MARK, width=2.2)
    for r, name, side in ((218, "A", "right"), (R0, "B", "above"), (390, "C", "above left"), (720, "D", "above")):
        c.point(f(r, total(r)), r=3.2, color=MARK)
        c.text(f(r, total(r)), name, pos=side, gap=5)
