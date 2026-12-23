"""Q1, Chapter 3, fig:ope-one-energy-each-time. One hundred energies drawn by lot from the equal sum of levels 1 and 2."""

from _q1_03 import E1, E2, INK, KINETIC, REAL, W95, dot, frame, page, random, text

from chb.figlib import figure

H = 2.05
rng = random.Random(6)
LIST = [E2 if rng.random() < 0.5 else E1 for _ in range(100)]
HIGH = LIST.count(E2)
MEAN = sum(LIST) / 100
assert 40 <= HIGH <= 60 and abs(MEAN - (E1 + E2) / 2) < 0.06


@figure("q1-03-one-energy-each-time", size=(W95, H), kind="graph",
        alt="One hundred dots from left to right in two rows. The upper row is at 1.504 electronvolts, the lower row at 0.376. The dots jump between the rows without a pattern. A dashed line runs between the rows and touches no dot.")
def each(c):
    page(c, W95, H)
    f = frame(c, (0, 101), (0, 1.75), (1.35, 1.0, 9.9, 4.55))
    f.axes("", "", "", "", xticks=(1, 20, 40, 60, 80, 100), yticks=(0, 0.376, 0.94, 1.504), over=0.25)
    text(c, 1.35, 4.95, "energy, eV", INK, "center")
    text(c, 5.6, 0.2, "number of the box", INK)
    for i, e in enumerate(LIST):
        dot(c, *f(i + 1, e), 0.062, KINETIC if e == E2 else REAL)
    c.segment(f(0, MEAN), f(101, MEAN), color=INK, width=1.1, dash="dashed")
    text(c, 10.1, f(0, E2)[1], f"level 2: {HIGH} times", KINETIC, "right", gap=0)
    text(c, 10.1, f(0, E1)[1], f"level 1: {100 - HIGH} times", REAL, "right", gap=0)
    text(c, 10.1, f(0, MEAN)[1], f"mean: {MEAN:.2f} eV", INK, "right", gap=0)
