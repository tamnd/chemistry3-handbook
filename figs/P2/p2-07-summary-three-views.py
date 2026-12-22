"""P2, Chapter 7, fig:cat-summary-three-views. The chapter on one page: two glasses, the cycle, three formulas."""

import math

from _p2_07 import IODIDE, MARK, PEROXIDE, SHAPES, glass

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
MORE = {**SHAPES, "I-": [("I", 0, 0)], "IO-": [("I", -0.55, 0), ("O", 0.55, 0)]}
HEADS = (("what you see", "months or a minute"), ("what the particles do", "round and round"),
         ("what the symbols say", "how fast, how far"))
MID, RADIUS = (13.0, 6.6), 2.7


def on(angle, r=RADIUS):
    a = math.radians(angle)
    return MID[0] + r * math.cos(a), MID[1] + r * math.sin(a)


@figure("p2-07-summary-three-views", size=(FULL, 3.1), kind="three-views",
        alt="Three columns. What you see: a glass of peroxide that stands still for months, and a glass with yeast that is full of "
            "foam within a minute. What the particles do: a cycle from the iodide ion to the ion IO minus and back. At each half "
            "turn a hydrogen peroxide molecule goes in. A water molecule comes out at the first, a water and an oxygen molecule at "
            "the second. What the symbols say: the factor of the rate constant, the equilibrium constant that stays, and the rate "
            "of an enzyme.")
def summary_three_views(c):
    ch.conserved({"H2O2": 2}, {"H2O": 2, "O2": 1})
    for x, (view, topic) in zip((3.5, 13.0, 22.6), HEADS, strict=True):
        c.text((x, 14.6), view, color="muted")
        c.text((x, 13.4), topic)
    for x in (7.6, 18.4):
        c.segment((x, 0.2), (x, 14.9), color="light", width=0.6, layer=BACK)
    glass(c, 0.5, 7.4, 2.5, 4.4, 0.3)
    glass(c, 0.5, 0.9, 2.5, 4.4, 0.25, foam=0.70, bubbles=8, seed=4, yeast=True)
    c.text((3.4, 9.6), "no yeast:", pos="right", gap=0)
    c.text((3.4, 8.5), "months", pos="right", gap=0, color=PEROXIDE)
    c.text((3.4, 3.4), "with yeast:", pos="right", gap=0)
    c.text((3.4, 2.3), "a minute", pos="right", gap=0, color=MARK)
    for a, b in ((55, -52), (232, 126)):
        pts = [on(a + (b - a) * i / 40) for i in range(41)]
        c.curve(pts[:-1], color=IODIDE, width=1.5)
        c.arrow(pts[-3], pts[-1], color=IODIDE, width=1.5)
    ch.molecule(c, on(90), "I-", r=0.5, shapes=MORE)
    ch.molecule(c, on(-90), "IO-", r=0.5, shapes=MORE)
    c.label((MID[0], MID[1] + RADIUS + 0.6), r"\mathrm{I^-}", pos="above", color=IODIDE, gap=2)
    c.label((MID[0], MID[1] - RADIUS - 0.6), r"\mathrm{IO^-}", pos="below", color=IODIDE, gap=2)
    for species, p, angle, way, turn in (("H2O2", (17.2, 8.7), 28, "in", 15), ("H2O", (17.2, 4.5), -28, "out", 0),
                                         ("H2O2", (8.9, 4.5), 208, "in", 15), ("H2O", (9.5, 9.3), 152, "out", 0),
                                         ("O2", (8.5, 8.2), None, "", 40)):
        ch.molecule(c, p, species, r=0.42, turn=turn, shapes=MORE)
        if angle is None:
            continue
        near, side = on(angle, RADIUS + 0.15), 1 if p[0] > MID[0] else -1
        far = (p[0] - side * 1.05, p[1] - 0.15)
        c.arrow(*((far, near) if way == "in" else (near, far)), color=PEROXIDE if way == "in" else "muted", width=0.9)
    c.text((13.0, 0.9), "the iodide is still there", color="muted")
    for y, law, words in ((10.7, r"\frac{k'}{k} = e^{(E_\mathrm{a} - E_\mathrm{a}')/RT}", "a lower hill is faster"),
                          (6.7, r"K = \frac{k_\mathrm{f}}{k_\mathrm{r}} = \frac{k_\mathrm{f}'}{k_\mathrm{r}'}", "the end stays the same"),
                          (2.7, r"r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}",
                           "full pockets set a limit")):
        c.label((22.6, y), law, pos="center")
        c.text((22.6, y - 1.7), words, color="muted")
