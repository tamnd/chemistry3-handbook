"""Q2, Chapter 13, fig:aga-microwaves. The errors of the constants of turning of two shapes: three kinds of places against the measured lines of 2004."""
from _q2_13 import FULL, HYBRID, INK, alanine, figure, frame, lines, num, page
from _q2 import by_others, computed

MASS = {"H": 1.00782503, "C": 12.0, "N": 14.0030740, "O": 15.9949146}
LINES = {"I": (5066.1455, 3100.9507, 2264.0131), "IIa": (4973.0546, 3228.3375, 2307.8090)}
BY_STUDY = {"I": (5061.61, 3070.85, 2273.39), "IIa": (4972.03, 3192.26, 2326.00)}
XTB = "#0F766E"


def constants(level, n):
    """The three constants in MHz, from the moments of inertia: the roots of a symmetric table by the rule of Jacobi."""
    a = [(MASS[r["atom"]], [float(r[k + "_angstrom"]) for k in "xyz"]) for r in alanine("shapes") if (r["level"], r["shape"]) == (level, n)]
    assert len(a) == 13, (level, n)
    whole = sum(m for m, _ in a)
    mid = [sum(m * p[k] for m, p in a) / whole for k in range(3)]
    a = [(m, [p[k] - mid[k] for k in range(3)]) for m, p in a]
    t = [[sum(m * ((sum(v * v for v in p) if i == j else 0) - p[i] * p[j]) for m, p in a) for j in range(3)] for i in range(3)]
    for _ in range(40):
        i, j = max(((0, 1), (0, 2), (1, 2)), key=lambda q: abs(t[q[0]][q[1]]))
        if abs(t[i][j]) < 1e-11:
            break
        w = (t[j][j] - t[i][i]) / (2 * t[i][j])
        s = (1 if w >= 0 else -1) / (abs(w) + (w * w + 1) ** 0.5)
        co = 1 / (s * s + 1) ** 0.5
        si = s * co
        r = [[float(x == y) for y in range(3)] for x in range(3)]
        r[i][i] = r[j][j] = co
        r[i][j], r[j][i] = si, -si
        t = [[sum(r[k][x] * t[k][m] * r[m][y] for k in range(3) for m in range(3)) for y in range(3)] for x in range(3)]
    return sorted((505379.0 / t[k][k] for k in range(3)), reverse=True)


OURS = {(level, s): constants(level, n) for level in ("GFN2-xTB", "B3LYP-D4") for s, n in (("I", "4"), ("IIa", "2"))}
MISS = {k: [100 * (a / b - 1) for a, b in zip(v, LINES[k[1]])] for k, v in [*OURS.items(), *((("study", s), v) for s, v in BY_STUDY.items())]}
CROSS = [100 * (a / b - 1) for a, b in zip(LINES["IIa"], LINES["I"])]
for k, v in MISS.items():
    print(k, [round(x, 2) for x in v])
print("IIa against I", [round(x, 2) for x in CROSS])


@figure("q2-13-alanine-against-the-microwaves", size=(FULL, 2.9), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 2.9)
    big = max(abs(x) for v in MISS.values() for x in v)
    top = int(big) + 1
    f = frame(c, (0, 8), (-top, top), (1.4, 1.35, 13.2, 6.0))
    f.axes("", "", xticks=(), yticks=tuple(range(-top, top + 1)), over=0)
    c.segment(f(0, 0), f(8, 0), color=INK, width=1.0)
    c.segment(f(4, -top), f(4, top), color="light", width=0.8)
    for i, s in enumerate(LINES):
        lines(c, f(2 + 4 * i, 0)[0], 0.45, "shape " + s, size="footnotesize")
        for j in range(3):
            x = 0.8 + 4 * i + 1.2 * j
            lines(c, f(x, 0)[0], 0.95, num(LINES[s][j], 0) + " MHz", color="muted", size="scriptsize")
            computed(c, f(x - 0.22, MISS["GFN2-xTB", s][j]), XTB)
            computed(c, f(x, MISS["B3LYP-D4", s][j]), HYBRID)
            by_others(c, f(x + 0.22, MISS["study", s][j]), INK)
    for x, words, col, mark in ((5.2, "GFN2-xTB", XTB, computed), (7.9, "B3LYP-D4", HYBRID, computed), (10.6, "study of 2023", INK, by_others)):
        mark(c, (x, 6.95), col)
        lines(c, x + 0.25, 6.95, words, pos="right", color=col, size="footnotesize")
    lines(c, 0.1, 6.95, "computed − measured, percent", pos="right", size="footnotesize")
