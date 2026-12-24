"""B1, Chapter 6, fig:hbn-check-carrier. Three invented carriers: X (n 1, half at 0.5 kPa), Y (n 3, 6 kPa), Z (n 3, 2 kPa)."""

from _b1 import page
from _b1_06 import curve, frame, load, words
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

H = 2.6
KINDS = {"X": (0.5, 1, "#0F6868"), "Y": (6.0, 3, "#B45309"), "Z": (2.0, 3, "#1D4ED8")}
assert [round(load(12, h, n) - load(4, h, n), 2) for h, n, _ in KINDS.values()] == [0.07, 0.66, 0.11]


@figure("b1-06-check-which-carrier", size=(FULL, H), kind="graph",
        alt="A graph with a fine grid: the share of taken seats against the pressure of oxygen. Curve X rises at once and is bent from the start. Curve Z is a steep S that crosses one half at 2 kilopascals. Curve Y is an S that crosses one half at 6 kilopascals. Dashed lines stand at 4 and 12 kilopascals.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 11.2, 4.8, xticks=range(15))
    for k in range(1, 10):
        c.segment(f(0, k / 10), f(14, k / 10), color="light", width=0.5, layer=BACK)
    for p in (4, 12):
        c.helper(f(p, 0), f(p, 1.03))
    for half, n, colour in KINDS.values():
        curve(c, f, half, n, colour)
    words(c, f(0.75, 0.64), "X", "above left", KINDS["X"][2])
    words(c, f(2.55, 0.62), "Z", "right", KINDS["Z"][2])
    words(c, f(6.9, 0.52), "Y", "right", KINDS["Y"][2])
