"""Q1, Chapter 10, fig:ion-in-steps. The function and the two costs after 0, 1, 2 or 3 steps; the still picture is step 2."""

from _q1_10 import FULL, GREY, INK, ION, KINETIC, PLUS, POTENTIAL, TOTAL, area, atom, exact, figure, frame, np, page, pair, proton, text, tint

H = 2.8
Z = ION.size(2.0)
ENDS = [(-0.5, 0.5, -1.0), ION.two(2.0), ION.two(2.0, Z), exact(2.0)]
AT = 2
NOW = [(ENDS[AT][i] - ENDS[0][i]) * ION.HARTREE for i in (1, 2, 0)]
assert [round(v, 2) for v in NOW] == [2.37, -4.72, -2.35]


@figure("q1-10-bond-in-three-steps", size=(FULL, H), kind="graph",
        alt="Left, the function along the line through the protons after the second step: two blue peaks with a saddle, and the free atom as a dashed line. Right, three bars against the free atom: kinetic energy 2.37 electronvolts higher, potential energy 4.72 lower, the sum 2.35 lower.")
def stage(c):
    page(c, FULL, H)
    xs = np.unique(np.concatenate([np.linspace(-4, 4, 201), [-1, 1]]))
    f = frame(c, (-4, 4), (0, 0.7), (0.4, 1.3, 7.2, 5.4))
    area(c, [f(-4, 0), *[f(x, pair(x, 2.0, 1, Z)) for x in xs], f(4, 0)], PLUS, 0.85)
    c.path([f(x, atom(x, -1)) for x in xs], color=GREY, width=1.2, dash="dashed")
    c.path([f(x, pair(x, 2.0, 1, Z)) for x in xs], color=PLUS, width=2.0)
    c.segment(f(-4, 0), f(4, 0), color=INK, width=0.6)
    for z, n in ((-1, "A"), (1, "B")):
        proton(c, *f(z, 0), 0.11)
        text(c, f(z, 0)[0], 1.2, n, pos="below", gap=2)
    text(c, 3.8, 6.3, "step 2: shrink", size="small")
    text(c, 0.4, 0.25, "dashed: the free atom", "#4B5563", "right", gap=0)
    g = frame(c, (0, 3), (-7, 4), (8.6, 0.7, 12.9, 6.2))
    c.segment(g(0, 0), g(3, 0), color=INK, width=0.8)
    text(c, 8.5, g(0, 0)[1], "0", pos="left", gap=1)
    for j, (v, col, name) in enumerate(zip(NOW, (KINETIC, POTENTIAL, TOTAL), ("kinetic", "potential", "sum"), strict=True)):
        c.path([g(j + 0.15, 0), g(j + 0.85, 0), g(j + 0.85, v), g(j + 0.15, v)], closed=True, color=col, width=1.0, fill=tint(col, 0.55 if j < 2 else 0.4))
        c.label(g(j + 0.5, v), f"{v:+.2f}".replace("+", "{+}").replace("-", "{-}"), pos="above" if v > 0 else "below", gap=2, color=col, size="footnotesize")
        text(c, *g(j + 0.5, 0), name, col, "below" if v > 0 else "above", gap=3)
    text(c, 10.75, 6.65, "eV against the free atom")
