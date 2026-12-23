"""Q1, Chapter 10, fig:ion-check-overlap. Four pairs of functions for the question about the overlap."""

from _q1_10 import INK, ION, MINUS, NARROW, PLUS, atom, figure, frame, math, np, page, proton, text, wave

H = 3.0
S = lambda R: ION.parts(R)[0]
assert [round(S(R), 3) for R in (3, 1, 2)] == [0.349, 0.858, 0.586]


@figure("q1-10-check-overlap", size=(NARROW, H), kind="graph",
        alt="Four graphs with two functions each. In a, two pointed hills at two protons 3 bohr apart. In b, the same two hills 1 bohr apart. In c, one round hill and one function that is minus on the left and plus on the right, both at one proton. In d, two hills 2 bohr apart.")
def four(c):
    page(c, NARROW, H)
    xs = np.unique(np.concatenate([np.linspace(-5, 5, 201), [-1.5, 1.5, -1, 1, -0.5, 0.5, 0]]))
    for i, (name, R) in enumerate((("a", 3.0), ("b", 1.0), ("c", None), ("d", 2.0))):
        x0, y0 = 0.35 + 6.35 * (i % 2), (4.6, 0.95)[i // 2]
        f = frame(c, (-5, 5), (0, 0.62), (x0, y0, x0 + 5.75, y0 + 2.4))
        c.segment(f(-5, 0), f(5, 0), color=INK, width=0.6)
        if R:
            for s in (-1, 1):
                wave(c, [f(z, atom(z, s * R / 2)) for z in xs], y0, width=1.5, fill=s < 0, k=0.78)
            for s in (-1, 1):
                proton(c, *f(s * R / 2, 0), 0.1)
            c.segment(f(-R / 2, 0) - np.array([0, 0.3]), f(R / 2, 0) - np.array([0, 0.3]), color=INK, width=0.6, arrow="<->")
            text(c, *(f(R / 2, 0) + np.array([0.1, -0.3])), f"{R:g} bohr", pos="right", gap=2)
        else:
            p = lambda z: z * math.exp(-abs(z)) / math.sqrt(math.pi)
            wave(c, [f(z, atom(z)) for z in xs], y0, width=1.5, fill=False)
            wave(c, [f(z, p(z)) for z in xs], y0, width=1.5, k=0.78)
            proton(c, *f(0, 0), 0.1)
            text(c, *f(2.0, p(2.0)), "p", PLUS, "above right", gap=2)
            text(c, *f(-2.4, p(-2.4)), "p", MINUS, "below left", gap=3)
            text(c, *f(0.5, 0.4), "s", PLUS, "right", gap=2)
        text(c, x0 + 0.1, y0 + 2.2, f"({name})", pos="right", gap=0, size="small")
