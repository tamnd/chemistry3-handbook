"""Q1, Chapter 4, fig:vib-same-curve-two-masses. The valley of H2 and D2 with the two lowest levels and the two ways out. The valley is from data/P1/pachucki-2010."""

from _q1_04 import FULL, INK, KINETIC, MOLE, PLUS, POTENTIAL, frame, np, page, rest, text
from _q1_04h2 import DEEP, valley

from chb.figlib import figure

H = 3.2
TOP = DEEP * MOLE
OUT = {"H2": 432.07, "D2": 439.6}                                 # kJ/mol, measured (Huber and Herzberg)
assert round(TOP) == 458 and all(abs(TOP - rest(n) - OUT[n]) < 0.2 for n in OUT)


@figure("q1-04-same-curve-two-masses", size=(FULL, H), kind="graph",
        alt="The valley of two hydrogen atoms against the distance from 40 to 300 picometres, 458 kilojoules per mole deep. Close above its floor lie two levels: H2 at 25.96 and D2 at 18.45. From each level an arrow goes up to the "
            "line of two free atoms: 432.1 for H2 and 439.6 for D2.")
def two(c):
    page(c, FULL, H)
    f = frame(c, (30, 300), (0, 520), (1.15, 0.95, 8.3, 7.2))
    f.axes("R", r"\mathrm{energy}", r"\mathrm{pm}", r"\mathrm{kJ/mol}", xticks=(50, 100, 150, 200, 250, 300), yticks=(0, 100, 200, 300, 400, 500), over=(0.15, 0.25))
    xs = np.linspace(38.6, 300, 300)
    c.path([f(x, y) for x, y in zip(xs, valley(xs) * MOLE) if y <= 520], color=POTENTIAL, width=1.9)
    c.segment(f(38, TOP), f(300, TOP), color=INK, width=0.8, dash="dashed")
    text(c, *f(205, TOP), "two free atoms", INK, "above", gap=3)
    for n, x, col in (("H2", 120, PLUS), ("D2", 205, KINETIC)):
        e = rest(n)
        c.segment(f(66 if n == "H2" else 68, e), f(x, e), color=col, width=1.4)
        c.arrow(f(x, e), f(x, TOP), color=col, width=1.4)
        text(c, *f(x, 330 if n == "H2" else 205), f"$\\mathrm{{{n[0]}_2}}$: {OUT[n]:.1f}", col, "left" if n == "H2" else "right", gap=4)
    # the floor in a larger scale
    g = frame(c, (55, 100), (0, 42), (9.7, 1.6, 12.9, 6.5))
    g.axes("", r"\mathrm{floor,\ enlarged}", xticks=(60, 80, 100), yticks=(0, 20, 40), over=(0.05, 0.25))
    zs = np.linspace(55, 100, 200)
    c.path([g(x, y) for x, y in zip(zs, valley(zs) * MOLE) if y <= 42], color=POTENTIAL, width=1.9)
    for n, col in (("H2", PLUS), ("D2", KINETIC)):
        e = rest(n)
        ends = [x for x in zs if valley(x) * MOLE <= e]
        c.segment(g(ends[0], e), g(ends[-1], e), color=col, width=1.6)
        text(c, *g(ends[-1], e), f"{e:.2f}", col, "right", gap=4)
