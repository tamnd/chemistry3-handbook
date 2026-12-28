"""M2, Chapter 5, Section 5.3: the sums of three squares, the lines of three lattices, and copper."""

import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_05 import (
    MARK,
    POTASH,
    SALT,
    WRONG,
    angle,
    data,
    draw,
    frame,
    lines,
    name,
    page,
    sticks,
)
from chb.figlib import FULL, WIDE, figure, table
from chb.figlib import physics as ph

SUMS = {}
for _k in itertools.product(range(5), repeat=3):
    if _k[0] >= _k[1] >= _k[2] and 0 < sum(i * i for i in _k) <= 16:
        SUMS.setdefault(sum(i * i for i in _k), []).append(_k)
BODY = [n for n in SUMS if n % 2 == 0]
FACE = [n for n in SUMS if any(len({i % 2 for i in k}) == 1 for k in SUMS[n])]
assert sorted(FACE) == [3, 4, 8, 11, 12, 16] and 7 not in SUMS and 15 not in SUMS


@figure("m2-05-squares-that-add", size=(FULL, 2.75), kind="drawing",
        alt="A table for the sums from 1 to 16 in two halves. Each row has the sum, the numbers of the plane, and a dot under simple, "
            "body-centred and face-centred. The rows of 7 and 15 are empty. Body-centred has the even sums, face-centred 3, 4, 8, 11, 12, 16.")
def squares(c):
    dot = r"$\bullet$"
    for at, span in ((0.0, range(1, 9)), (6.9, range(9, 17))):
        rows = []
        for n in span:
            k = SUMS.get(n)
            rows.append([str(n), ", ".join(name(q) for q in k) if k else "none", dot if k else "", dot if n in BODY else "", dot if n in FACE else ""])
        t = table.Table(c, rows, head=["sum", "numbers", "P", "I", "F"], widths=(0.95, 1.85, 0.8, 0.8, 0.8), height=0.55, at=(at, 0))
        for i, n in enumerate(span):
            if n not in SUMS:
                t.tint(row=i, color=WRONG, k=0.88)
            elif n in FACE:
                t.tint(row=i, col=4, color=MARK)
        for i, n in enumerate(span):
            if n in BODY:
                t.tint(row=i, col=3, color=POTASH, k=0.85)


EDGE = 400.0


def ladder(c, y, sums, color, words, axis):
    f = frame(c, (3.0, y, 12.1, y + 1.35), 20, 100, range(20, 101, 20), numbers=axis, axis=axis, top=1.0)
    for n in sums:
        at = angle(EDGE / math.sqrt(n))
        c.segment(f(at, 0), f(at, 0.72), color=color, width=1.5)
        c.label(f(at, 0.72), str(n), pos="above", gap=1.5, size="footnotesize", color=color)
    c.text((0.05, y + 0.55), words, pos="right", gap=0, color=color)


@figure("m2-05-ladder-of-three-lattices", size=(FULL, 2.55), kind="graph",
        alt="Three rows of upright lines for a cube with an edge of 400 pm. The simple lattice has lines for 1, 2, 3, 4, 5, 6, 8 and so on, "
            "with a gap at 7. The body-centred lattice has the even numbers. The face-centred lattice has 3 and 4 close together, then 8, "
            "then 11 and 12, then 16.")
def three(c):
    page(c, FULL, 2.55)
    top = [n for n in sorted(SUMS) if angle(EDGE / math.sqrt(n)) < 100]
    ladder(c, 4.55, top, SALT, "simple (P)", False)
    ladder(c, 2.65, [n for n in top if n in BODY], POTASH, "body-centred (I)", False)
    ladder(c, 0.75, [n for n in top if n in FACE], MARK, "face-centred (F)", True)


@figure("m2-05-index-copper", size=(FULL, 2.2), kind="graph",
        alt="The measured lines of copper from 40 to 100 degrees: 111 at 43.3, 200 at 50.4, 220 at 74.1, 311 at 89.9 and 222 at 95.1 degrees. "
            "Under the axis stand the sums 3, 4, 8, 11 and 12.")
def copper(c):
    page(c, FULL, 2.2)
    f = frame(c, (0.5, 1.25, 11.9, 4.7), 40, 100, range(40, 101, 10))
    rows = lines("Cu", 40, 100, measured=True)
    sticks(c, f, rows, POTASH, width=2)
    for hkl, at, s in rows:
        y = math.sqrt(s / 100)
        c.label(f(at, y), name(hkl), pos="above", gap=2, color=POTASH)
        c.label(f(at, 0) + (0, -0.72), str(sum(i * i for i in hkl)), pos="center", color=MARK)
    c.text((0.0, 0.53), "sum", pos="right", gap=0, color=MARK)


@figure("m2-05-edge-from-each-line", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The edge of copper from each of eight lines against the angle. The dots lie between 361.4 and 361.7 pm. Dashed curves show what "
            "a shift of 0.02 degrees does: 0.16 pm at 43 degrees and 0.02 pm at 145 degrees.")
def edges(c):
    f = ph.Frame(c, (30, 160), (361.0, 362.0), box=(0, 0, 9.0, 4.9))
    f.axes(r"2\theta", "a", r"{}^\circ", "pm", xticks=range(40, 161, 20), yticks=[361.0, 361.2, 361.4, 361.6, 361.8, 362.0],
           yticklabels=["361.0", "361.2", "361.4", "361.6", "361.8", "362.0"], over=0.2)
    shift = math.radians(0.02) / 2
    for s in (1, -1):
        f.curve(lambda x, s=s: 361.50 * (1 + s * shift / math.tan(math.radians(x / 2))), 32, 160, color="muted", width=0.8, dash="dashed")
    c.segment(f(30, 361.5), f(160, 361.5), color=MARK, width=0.9)
    for hkl, d, _ in data.lines("Cu"):
        c.point(f(data.two_theta(d), 100 * d * math.sqrt(sum(i * i for i in hkl))), color=POTASH, r=2.4)
    c.text(f(74, 361.71), "shift of 0.02 degrees", pos="right", gap=2, color="mutedtext")
    c.segment(f(74, 361.71), f(56, 361.63), color="muted", width=0.5)


@figure("m2-05-check-index", size=(FULL, 1.9), kind="graph",
        alt="A computed pattern of a cubic metal with four peaks at 38.1, 44.3, 64.4 and 77.5 degrees, without numbers.")
def four(c):
    page(c, FULL, 1.9)
    f = frame(c, (0.5, 0.75, 11.9, 3.9), 30, 80, range(30, 81, 10))
    rows = lines("Ag", 30, 80, measured=True)
    draw(c, f, rows, SALT)
    for _, at, s in rows:
        c.text(f(at, math.sqrt(s / 100)), rf"{at:.1f}$^\circ$", pos="above", gap=2, size="footnotesize")


