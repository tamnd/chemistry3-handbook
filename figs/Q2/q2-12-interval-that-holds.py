"""Q2, Chapter 12, fig:err-holds. The error of each molecule with the interval from the others of its kind."""
from _q2_12 import BAD, COLORS, FULL, KINDS, PLURAL, STRUT, figure, frame, lines, mark, math, np, num, of, page, tint


@figure("q2-12-interval-that-holds", size=(FULL, 3.3), kind="graph",
        alt="74 points with a pale bar behind each, kind by kind. 70 points lie in their bar. Four lie outside and have a ring: one alkene, one molecule with a benzene ring, one alcohol, one ketone. The bars of the alkenes and alcohols are short, the bars of the esters are long.")
def chart(c):
    page(c, FULL, 3.3)
    student = {5: 2.571, 8: 2.306, 9: 2.262, 13: 2.160, 19: 2.093}        # for n - 2 free distances
    f = frame(c, (-1, 84), (-8, 9), (1.1, 1.35, 13.3, 7.4))
    t = (-8, -4, 0, 4, 8)
    f.axes("", "", xticks=(), yticks=t, yticklabels=[num(v, 0) for v in t], grid=True, over=0)
    c.segment(f(-1, 0), f(84, 0), color="ink", width=0.9)
    x, out = 0, []
    for k in KINDS:
        rs = of(k)
        d = np.array([r["d"] for r in rs])
        start = x
        for i, r in enumerate(rs):
            o = np.delete(d, i)
            half = student[len(o) - 1] * o.std(ddof=1) * math.sqrt(1 + 1 / len(o))
            a, b = f(x - 0.4, o.mean() - half), f(x + 0.4, o.mean() + half)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=None, fill=tint(COLORS[k], 0.72))
            if abs(r["d"] - o.mean()) > half:
                out.append(r["name"])
                c.circle(f(x, r["d"]), 0.17, color=BAD, width=1.6)
            mark(c, f(x, r["d"]), k, r=0.055)
            x += 1
        lines(c, f((start + x - 1) / 2, 0)[0], 0.95, *{"benzene with a chain": ("benzene", "with a chain")}.get(k, (PLURAL[k],)))
        x += 2
    assert sorted(out) == ["decan-1-ol", "decan-2-one", "hexylbenzene", "pent-1-ene"], out
    lines(c, 0.3, 7.85, "error, kJ/mol. A ring marks a point outside its bar.", pos="right", color="muted", size="footnotesize")
