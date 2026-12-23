"""Q1, Chapter 9, fig:nud-turns-bad. The size of the terms of the series of hydrogen in a field, for two fields.

The coefficients are computed here with fractions, order by order: the function of each order is a sum of cos-polynomials times powers of r
times exp(-r), and the energy of the next order is its area with z times the first function."""

from fractions import Fraction as Fr

from _q1_09 import INK, NEAR, PLUS, TOTAL, frame, math, page, second, text

from chb.figlib import figure

H = 3.0


def stark(top):
    area = lambda d: 4 * sum((c * Fr(math.factorial(p + 2), 2 ** (p + 3)) for (el, p), c in d.items() if el == 0), Fr(0))

    def times_z(d):
        out = {}
        for (el, p), c in d.items():
            out[(el + 1, p + 1)] = out.get((el + 1, p + 1), 0) + c * Fr(el + 1, 2 * el + 1)
            if el:
                out[(el - 1, p + 1)] = out.get((el - 1, p + 1), 0) + c * Fr(el, 2 * el + 1)
        return out

    waves, e = [{(0, 0): Fr(1)}], [Fr(-1, 2)]
    for k in range(1, top + 1):
        push = times_z(waves[k - 1])
        e.append(area(push))
        b = {q: -c for q, c in push.items()}
        for j in range(1, k + 1):
            for q, c in waves[k - j].items():
                b[q] = b.get(q, 0) + e[j] * c
        a = {}
        for el in {q[0] for q in b}:
            before = Fr(0)
            for p in range(max(p for (m, p) in b if m == el), max(el - 2, -1), -1):
                before = (b.get((el, p), 0) + Fr(1, 2) * ((p + 2) * (p + 3) - el * (el + 1)) * before) / (p + 1)
                a[(el, p + 1)] = before
        a = {q: c for q, c in a.items() if c}
        if any(q[0] == 0 for q in a):
            a[(0, 0)] = a.get((0, 0), 0) - area(a)
        waves.append(a)
    return e


MOST = 14
E = stark(2 * MOST)
terms = lambda f: [abs(float(E[2 * n]) * f ** (2 * n)) for n in range(1, MOST + 1)]
assert [float(-E[2 * k + 2]) for k in range(3)] == [second(k) for k in range(3)] and all(e == 0 for e in E[1::2])
FAR, NEARER = terms(0.05), terms(0.03)
assert FAR.index(min(FAR)) == 5 and NEARER.index(min(NEARER)) == 10


@figure("q1-09-series-that-turns-bad", size=(NEAR, H), kind="graph",
        alt="A graph with a logarithmic scale of the size of the terms 1 to 14. For the field 0.05 the points fall from 0.006 to a lowest one at the sixth term, about 0.00002, and then rise. For the field 0.03 they fall from 0.002 to the eleventh term, about a hundred millionth, and then rise slowly.")
def bad(c):
    page(c, NEAR, H)
    low = math.floor(math.log10(min(NEARER)))
    f = frame(c, (0, 14.5), (low, -2), (1.7, 1.15, 11.2, 6.7))
    f.axes("", r"\mathrm{term}/E_\mathrm{h}", xticks=[2, 4, 6, 8, 10, 12, 14], yticks=list(range(low, -1)), yticklabels=[f"10^{{{k}}}" if k % 2 == 0 else "" for k in range(low, -1)], over=0.2)
    text(c, 6.4, 0.35, "number of the term")
    for vals, col, words, at, pos in ((FAR, PLUS, "$F = 0.05$", 10, "below right"), (NEARER, TOTAL, "$F = 0.03$", 6, "above right")):
        pts = [f(k + 1, math.log10(v)) for k, v in enumerate(vals) if math.log10(v) <= -2]
        c.path(pts, color=col, width=1.1)
        best = vals.index(min(vals))
        for k, p in enumerate(pts):
            c.circle(p, 0.09, n=24, color=col, width=1.0, fill="#FFFFFF" if k == best else col)
        c.circle(pts[best], 0.2, n=36, color=INK, width=0.9)
        text(c, *pts[at - 1], words, col, pos, gap=5)
    text(c, *f(6, math.log10(FAR[5])), "stop here", INK, "below", gap=9)
    text(c, *f(11, math.log10(NEARER[10])), "stop here", INK, "above", gap=9)
