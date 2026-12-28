"""Q2, Chapter 4, fig:min-too-early. The walk of ethanol in x, y and z, with the end by loose marks and the end by the marks of the program."""
from _q2_04 import BAD, FULL, GOOD, HF, KJ, STRUT, computed, figure, frame, lines, math, np, page, walk

LOOSE = (1.7e-3, 2.5e-3, 0.67, 1.0)            # mean and largest slope in E_h/bohr, mean and largest step in pm


def step(a, b):
    """The mean and the largest way of an atom between two shapes, after the second one is laid on the first."""
    a, b = a - a.mean(axis=0), b - b.mean(axis=0)
    u, _, v = np.linalg.svd(a.T @ b)
    d = np.linalg.norm(a @ u @ np.diag([1, 1, np.sign(np.linalg.det(u @ v))]) @ v - b, axis=1)
    return math.sqrt((d ** 2).mean()), d.max()


@figure("q2-04-stopped-too-early", size=(FULL, 2.8), kind="graph",
        alt="A graph of the energy above the end against the number of the calculation, 1 to 37. The energy falls fast to 1 kJ/mol and then slowly. A red mark at calculation 9 stands at 0.7 kJ/mol, and a green mark at calculation 37 stands at zero.")
def chart(c):
    page(c, FULL, 2.8)
    w = walk("ethanol-plain")
    h = [(q["E"] - w[-1]["E"]) * KJ for q in w]
    first = next(k for k in range(1, len(w)) if all(a < b for a, b in zip((w[k]["rms"], w[k]["max"], *step(w[k - 1]["xyz"], w[k]["xyz"])), LOOSE, strict=True)))
    assert first + 1 == 9 and round(h[first], 1) == 0.7 and len(w) == 37
    f = frame(c, (0, 38.5), (0, 3.2), (1.5, 1.2, 12.9, 6.4))
    f.axes("", "", xticks=(1, 5, 10, 15, 20, 25, 30, 35), yticks=(0, 1, 2, 3), grid=True, over=0)
    lines(c, 7.2, 0.42, "number of the calculation")
    c.text((1.5, 6.75), STRUT + "energy above the end, kJ/mol", pos="right", gap=0)
    p = [f(k + 1, v) for k, v in enumerate(h) if v < 3.2]
    k0 = next(k for k, v in enumerate(h) if v < 3.2)
    t = (3.2 - h[k0]) / (h[k0 - 1] - h[k0])
    c.path([f(k0 + 1 - t, 3.2), *p], color=HF, width=1.5)
    for q in p:
        computed(c, q, HF, r=1.8)
    a, b = f(first + 1, h[first]), f(37, 0)
    c.point(a, color=BAD, r=3.2)
    c.point(b, color=GOOD, r=3.2)
    c.segment(a + (0.08, 0.15), a + (0.62, 1.25), color=BAD, width=0.9)
    c.text(a + (0.7, 1.45), STRUT + "loose marks: the end after 9, still 0.7 too high", pos="right", gap=0, color=BAD, halo=True)
    c.segment(b + (-0.08, 0.15), b + (-0.5, 0.95), color=GOOD, width=0.9)
    c.text(b + (0.35, 1.15), STRUT + "the usual marks: the end after 37", pos="left", gap=0, color=GOOD, halo=True)
