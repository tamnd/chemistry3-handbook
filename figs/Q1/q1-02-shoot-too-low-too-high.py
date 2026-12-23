"""Q1, Chapter 2, fig:box-shoot-too-low-too-high. Three trial energies with the rule of the pencil, in steps of 0.05 nm."""

from _q1_02 import BACK, FULL, INK, KINETIC, PLUS, POTENTIAL, WALL, frame, page, pencil, text, tint

from chb.figlib import figure

H = 3.0
LOW, HIGH = pencil(0.27), pencil(0.28)
assert [round(LOW[1][i], 3) for i in (13, 16)] == [0.079, 0.189] and [round(HIGH[1][i], 2) for i in (16, 20)] == [-0.21, -1.97]
a, b = 0.27, 0.28
for _ in range(60):
    m = (a + b) / 2
    a, b = (m, b) if pencil(m, 1.6)[1][-1] > 0 else (a, m)
LEVEL = a
assert round(LEVEL, 4) == 0.2745


@figure("q1-02-shoot-too-low-too-high", size=(FULL, H), kind="graph",
        alt="The height against the distance from the middle of the well, 0 to 1.1 nanometres, with a dot for each step. The three curves are one curve up to the wall at 0.5. In the wall the curve for 0.27 electronvolts "
            "turns up and leaves the picture, the one for 0.28 goes down through the axis, and the one for 0.2745 lies down on the axis.")
def shoot3(c):
    page(c, FULL, H)
    f = frame(c, (0, 1.1), (-1.15, 1.2), (1.1, 0.5, 11.6, 6.6))
    c.path([f(0.5, -1.15), f(1.1, -1.15), f(1.1, 1.2), f(0.5, 1.2)], closed=True, color=None, fill=tint(WALL, 0.88), layer=BACK)
    f.axes("x", r"\mathrm{height}", r"\mathrm{nm}", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(-1, -0.5, 0, 0.5, 1), over=0.3, xat=0)
    for energy, col, r in ((0.27, KINETIC, 1.7), (LEVEL, PLUS, 1.7), (0.28, POTENTIAL, 1.7)):
        pts = [(x, y) for x, y in zip(*pencil(energy, 1.1)) if -1.15 <= y <= 1.2]
        c.path([f(*p) for p in pts], color=col, width=1.4)
        for p in pts:
            c.point(f(*p), color=col, r=r)
    text(c, *f(0.94, 1.0), "0.27 eV: too low", KINETIC, "left", gap=5)
    text(c, *f(0.92, -0.9), "0.28 eV: too high", POTENTIAL, "left", gap=6)
    text(c, *f(1.1, 0.0), "0.2745 eV", PLUS, "above", gap=5)
    text(c, *f(0.25, -0.75), "well", INK)
    text(c, *f(0.6, -0.75), "wall", INK)
