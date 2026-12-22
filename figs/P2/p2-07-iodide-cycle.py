"""P2, Chapter 7, fig:cat-iodide-cycle. One turn of the cycle: two peroxide molecules in, water and oxygen out, iodide back.
The moving figure is interactive/iodide-cycle."""

import math

from _p2_07 import IODIDE, PEROXIDE, SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
MORE = {**SHAPES, "I-": [("I", 0, 0)], "IO-": [("I", -0.55, 0), ("O", 0.55, 0)]}
IN, OUT = {"H2O2": 2}, {"H2O": 2, "O2": 1}
RADIUS, MID = 2.0, (6.5, 0.0)
# What goes in and out: species, place, turn, words, the angle where its arrow meets the circle.
LOOSE = (("H2O2", (11.2, 1.5), 15, "in", 28), ("H2O", (11.2, -1.5), 0, "out", -28),
         ("H2O2", (1.8, -1.5), 15, "in", 208), ("H2O", (2.3, 1.75), 0, "out", 152), ("O2", (0.9, 1.35), 40, "", None))


def on(angle, r=RADIUS):
    a = math.radians(angle)
    return MID[0] + r * math.cos(a), MID[1] + r * math.sin(a)


@figure("p2-07-iodide-cycle", size=(FULL, 2.7), kind="mechanism",
        alt="A circle with the iodide ion at the top and the hypoiodite ion, IO minus, at the bottom. On the right, step 1: a "
            "hydrogen peroxide molecule goes in and a water molecule comes out. On the left, step 2: a second hydrogen peroxide "
            "molecule goes in, and a water molecule and an oxygen molecule come out. The circle closes at iodide.")
def iodide_cycle(c):
    ch.conserved(IN, OUT)
    drawn = {s: sum(1 for b in LOOSE if b[0] == s) for s in ("H2O2", "H2O", "O2")}
    assert drawn == {**IN, **OUT}
    for a, b in ((62, -57), (237, 118)):
        n = 40
        pts = [on(a + (b - a) * i / n) for i in range(n + 1)]
        c.curve(pts[:-1], color=IODIDE, width=1.6)
        c.arrow(pts[-3], pts[-1], color=IODIDE, width=1.6)
    ch.molecule(c, on(90), "I-", r=0.42, shapes=MORE)
    ch.molecule(c, on(-90), "IO-", r=0.42, shapes=MORE)
    c.label((MID[0], RADIUS + 0.55), r"\mathrm{I^-}", pos="above", color=IODIDE, gap=2)
    c.label((MID[0], -RADIUS - 0.55), r"\mathrm{IO^-}", pos="below", color=IODIDE, gap=2)
    c.text(on(0, RADIUS - 0.15), "step 1", pos="left", color=IODIDE)
    c.text(on(180, RADIUS - 0.15), "step 2", pos="right", color=IODIDE)
    for species, p, turn, way, angle in LOOSE:
        ch.molecule(c, p, species, r=0.36, turn=turn, shapes=MORE)
        if angle is None:
            continue
        near, side = on(angle, RADIUS + 0.12), 1 if p[0] > MID[0] else -1
        far = (p[0] - side * 1.0, p[1])
        if way == "in":
            c.arrow(far, near, color=PEROXIDE, width=1.0)
        else:
            c.arrow(near, far, color="muted", width=1.0)
    c.label((11.2, 2.25), r"\mathrm{H_2O_2}", pos="above", gap=2)
    c.label((11.2, -2.1), r"\mathrm{H_2O}", pos="below", gap=2)
    c.label((1.8, -2.25), r"\mathrm{H_2O_2}", pos="below", gap=2)
    c.label((1.6, 2.3), r"\mathrm{H_2O + O_2}", pos="above", gap=2)
