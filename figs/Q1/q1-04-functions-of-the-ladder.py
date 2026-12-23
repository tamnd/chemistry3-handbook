"""Q1, Chapter 4, fig:vib-functions-of-the-ladder. The functions v = 0 to 3 of a spring on their equal levels, with the nodes as dots."""

from _q1_04 import INK, MOST, POTENTIAL, TOTAL, frame, math, np, page, psi, text, wave

from chb.figlib import figure

H = 3.5
NODES = {0: (), 1: (0.0,), 2: (-math.sqrt(0.5), math.sqrt(0.5)), 3: (-math.sqrt(1.5), 0.0, math.sqrt(1.5))}
for _v, _xs in NODES.items():
    assert all(abs(float(psi(_v, x))) < 1e-9 for x in _xs)


@figure("q1-04-functions-of-the-ladder", size=(MOST, H), kind="graph",
        alt="A parabola with four levels at one half, three halves, five halves and seven halves of a step. On each level lies its function, with no, one, two and three nodes, marked by dots. Outside of the parabola each "
            "function sinks to zero. Arrows at the side show that the three steps are equal.")
def ladder(c):
    page(c, MOST, H)
    f = frame(c, (-4.2, 4.2), (0, 4.3), (1.2, 0.95, 9.4, 8.15))
    f.axes("x/b", r"E/\hbar\omega", xticks=(-4, -2, 0, 2, 4), yticks=(0, 1, 2, 3, 4), grid=False, over=(0.15, 0.3))
    f.curve(lambda q: q * q / 2, -2.93, 2.93, color=POTENTIAL, width=1.2)
    for v in range(4):
        base = f(0, v + 0.5)[1]
        c.segment(f(-4.2, v + 0.5), f(4.2, v + 0.5), color=TOTAL, width=0.5)
        wave(c, [(f(q, 0)[0], base + 0.95 * float(psi(v, q))) for q in np.linspace(-4.1, 4.1, 300)], base)
        for x in NODES[v]:
            c.circle((f(x, 0)[0], base), 0.07, n=24, color=INK, fill=INK)
        text(c, f(4.2, 0)[0] + 0.15, base, f"$v = {v}$", INK, "right", gap=1)
        if v:
            x = f(4.2, 0)[0] + 1.75
            c.arrow((x, base - (f(0, 1)[1] - f(0, 0)[1])), (x, base), color=INK, width=0.9)
            text(c, x, base - 0.5 * (f(0, 1)[1] - f(0, 0)[1]), r"$\hbar\omega$", INK, "right", gap=3)
