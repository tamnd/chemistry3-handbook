"""Q1, Chapter 10, fig:ion-three-steps. Share, shrink and settle at 2 bohr: the function before and after, and the two costs."""

from _q1_10 import FULL, GREY, INK, ION, KINETIC, PLUS, POTENTIAL, TOTAL, area, atom, exact, figure, frame, math, np, page, pair, proton, text, tint

H = 3.6
Z = ION.size(2.0)
ENDS = [(-0.5, 0.5, -1.0), ION.two(2.0), ION.two(2.0, Z), exact(2.0)]
STEPS = [tuple((b[i] - a[i]) * ION.HARTREE for i in (1, 2, 0)) for a, b in zip(ENDS, ENDS[1:])]
STEPS.append(tuple(sum(s[i] for s in STEPS) for i in range(3)))
assert round(Z, 2) == 1.24
assert [[round(v, 2) for v in s] for s in STEPS] == [[-3.10, 1.63, -1.46], [5.47, -6.36, -0.89], [0.41, -0.85, -0.44], [2.78, -5.57, -2.79]]
SHAPE = ION.exact(2.0)[3]


def best(z):
    return float(ION.psi(SHAPE, np.array([float(z)]), np.array([1e-9]))[0])


LOOKS = (lambda z: atom(z, -1), lambda z: pair(z, 2.0), lambda z: pair(z, 2.0, 1, Z), best)
assert math.isclose(best(0.3) ** 2, float(ION.cloud("exact", 2.0)(np.array([0.3]), np.array([1e-9]))[0]), rel_tol=1e-9)


@figure("q1-10-three-steps-of-a-bond", size=(FULL, H), kind="graph",
        alt="Four columns. Top, the function along the line through the protons before each step, dashed, and after it, blue: one peak becomes two lower ones, these become higher and narrower, and then they lean towards each other. Bottom, three bars in each column for kinetic, potential and total energy: share minus 3.10, plus 1.63, minus 1.46; shrink plus 5.47, minus 6.36, minus 0.89; settle plus 0.41, minus 0.85, minus 0.44; together plus 2.78, minus 5.57, minus 2.79 electronvolts.")
def steps(c):
    page(c, FULL, H)
    xs = np.unique(np.concatenate([np.linspace(-4, 4, 161), [-1, 1]]))
    names = ("1 share", "2 shrink", "3 settle", "together")
    k = 0.31                                                       # cm for an electronvolt
    for i, (name, s) in enumerate(zip(names, STEPS, strict=True)):
        x0 = 0.35 + 3.3 * i
        if i == 3:
            c.path([(x0 - 0.2, 0.1), (x0 + 3.05, 0.1), (x0 + 3.05, 9.0), (x0 - 0.2, 9.0)], closed=True, color=None, fill="#F1F5F9", layer=0)
        f = frame(c, (-4, 4), (0, 0.7), (x0, 6.1, x0 + 2.85, 8.0))
        before, after = (LOOKS[0], LOOKS[3]) if i == 3 else LOOKS[i:i + 2]
        area(c, [f(-4, 0), *[f(x, after(x)) for x in xs], f(4, 0)], PLUS, 0.85)
        c.path([f(x, before(x)) for x in xs], color=GREY, width=1.0, dash="dashed")
        c.path([f(x, after(x)) for x in xs], color=PLUS, width=1.7)
        c.segment(f(-4, 0), f(4, 0), color=INK, width=0.6)
        for z in (-1, 1):
            proton(c, *f(z, 0), 0.08)
        text(c, x0 + 1.42, 8.65, name, size="small")
        base = 3.15
        c.segment((x0, base), (x0 + 2.85, base), color=INK, width=0.6)
        for j, (v, col) in enumerate(zip(s, (KINETIC, POTENTIAL, TOTAL), strict=True)):
            a = x0 + 0.12 + 0.92 * j
            c.path([(a, base), (a + 0.72, base), (a + 0.72, base + k * v), (a, base + k * v)], closed=True, color=col, width=0.9, fill=tint(col, 0.55 if j < 2 else 0.4))
            c.label((a + 0.36, base + k * v), f"{v:+.2f}".replace("+", "{+}").replace("-", "{-}"), pos="above" if v > 0 else "below", gap=2, color=col, size="footnotesize")
    for j, (words, col) in enumerate((("kinetic", KINETIC), ("potential", POTENTIAL), ("sum, in eV", TOTAL))):
        c.path([(0.47 + 2.3 * j, 0.25), (0.72 + 2.3 * j, 0.25), (0.72 + 2.3 * j, 0.5), (0.47 + 2.3 * j, 0.5)], closed=True, color=col, width=0.9, fill=tint(col, 0.55))
        text(c, 0.8 + 2.3 * j, 0.37, words, col, "right", gap=1)
