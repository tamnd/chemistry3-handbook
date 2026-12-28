"""Q2, Chapter 4, fig:min-list-of-waves. The wavenumbers of bent water, flat ammonia and straight water."""
from _q2_04 import BAD, FULL, HYBRID, STRUT, figure, frame, lines, num, page, rows


@figure("q2-04-list-of-waves-as-a-test", size=(FULL, 2.6), kind="graph",
        alt="Three rows over one axis from minus 2000 to 5000. Bent water has three blue marks at 1776, 4113 and 4212. Flat ammonia has a red mark at minus 972 and five blue ones from 1668 to 4036. Straight water has two red marks together at minus 1769 and two blue ones at 4285 and 4702.")
def chart(c):
    page(c, FULL, 2.6)
    waves = {}
    for r in rows("Q2", "walks", "extract", "waves.csv"):
        waves.setdefault(r["shape"], []).append(float(r["wave_per_cm"]))
    f = frame(c, (-2100, 5000), (0, 3), (3.1, 1.15, 12.9, 6.3))
    f.axes("", "", xticks=(-2000, -1000, 0, 1000, 2000, 3000, 4000, 5000), yticks=(), over=0)
    c.polygon([(3.1, 1.15), (f(0, 0)[0], 1.15), (f(0, 0)[0], 6.3), (3.1, 6.3)], color=None, fill="#FDF0F3")
    c.segment(f(0, 0), f(0, 3), color="ink", width=1.0, dash="dashed")
    lines(c, 8.0, 0.4, "wavenumber, cm$^{-1}$")
    for i, (key, name, want) in enumerate((("water-bent", "bent water", 0), ("ammonia-flat", "flat ammonia", 1), ("water-straight", "straight water", 2))):
        v = waves[key]
        assert sum(w < 0 for w in v) == want
        y = 5.25 - 1.6 * i
        c.text((0.15, y + 0.2), STRUT + name, pos="right", gap=0)
        c.text((0.15, y - 0.22), STRUT + ("none below zero" if want == 0 else f"{want} below zero"), pos="right", gap=0, color=BAD if want else "muted", size="footnotesize")
        c.segment((3.1, y - 0.45), (12.9, y - 0.45), color="light", width=0.7)
        groups = []
        for w in v:
            if groups and abs(groups[-1][0] - w) < 1:
                groups[-1][1] += 1
            else:
                groups.append([w, 1])
        last = -9
        for w, n in groups:
            x = f(w, 0)[0]
            color = BAD if w < 0 else HYBRID
            for m in range(n):
                c.segment((x + 0.07 * m, y - 0.45), (x + 0.07 * m, y + 0.2), color=color, width=2.0)
            up = x - last < 1.0
            c.text((x + 0.03, y + (0.82 if up else 0.42)), STRUT + num(w, 0) + (f" (×{n})" if n > 1 else ""), gap=0, color=color, size="footnotesize")
            last = x
