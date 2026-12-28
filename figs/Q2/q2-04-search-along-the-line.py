"""Q2, Chapter 4, fig:min-search. The height along the slope from (-0.74, 1.17), and the two tries of the search."""
from _q2_04 import BAD, FULL, GOOD, HYBRID, MB, STRUT, figure, frame, height, lines, np, num, page


@figure("q2-04-search-along-the-line", size=(FULL, 2.9), kind="graph",
        alt="A curve of the height against the length of the step along the direction downhill. It falls from the start to a lowest place and rises again on the other side. A try far out on the right stands higher than the start and is crossed out. The second try has half the length. It stands below the start and is taken.")
def chart(c):
    page(c, FULL, 2.9)
    x, y = MB.search(-1.0, 0.8)[0][4]
    assert (round(x, 2), round(y, 2)) == (-0.74, 1.17)
    e, gx, gy, *_ = MB.surface(x, y)
    n = np.hypot(gx, gy)
    tries, t = [], 0.001
    while True:
        h = height(x - t * gx, y - t * gy)
        tries.append((t * n, h, t))
        if h <= e - 1e-4 * t * n * n:
            break
        t /= 2
    far = tries[0][0]
    line = lambda d: height(x - d * gx / n, y - d * gy / n)
    ds = np.linspace(0, 1.08 * far, 200)
    hs = np.array([line(d) for d in ds])
    top = max(h for _, h, _ in tries)
    f = frame(c, (0, 1.12 * far), (hs.min() - 2, max(top, hs.max()) + 2), (1.75, 1.2, 12.9, 6.6))
    f.axes("", "", xticks=(), yticks=(), over=0.1)
    c.text((1.75, 6.95), STRUT + "height", pos="right", gap=0)
    lines(c, 7.3, 0.4, "length of the step along the direction downhill")
    f.curve((ds, hs), color="#6B7280", width=1.8)
    c.segment(f(0, e), f(1.1 * far, e), color="light", width=1.0, dash="dashed")
    c.point(f(0, e), color="ink", r=2.8)
    c.text(f(0, e) + (0.2, 0.32), STRUT + f"start, {num(e, 1)}", pos="right", gap=0)
    for i, (d, h, k) in enumerate(tries):
        ok = i == len(tries) - 1
        p, color = f(d, h), GOOD if ok else BAD
        c.segment((p[0], 1.2), p, color=color, width=0.9, dash="dashed")
        if ok:
            c.point(p, color=color, r=3.0)
        else:
            for s in (1, -1):
                c.segment(p - (0.14, 0.14 * s), p + (0.14, 0.14 * s), color=color, width=2.2)
        c.text((p[0], 0.92), STRUT + f"{1000 * k:g}", gap=0, size="footnotesize", color=color)
        c.text(p + (0.25 if ok else -0.3, -0.3 if ok else 0.1), STRUT + f"try {i + 1}: {num(h, 1)}" + (", taken" if ok else ", too high"), pos="right" if ok else "left", gap=0, color=color, halo=True)
    c.text((1.6, 0.92), STRUT + "$1000\\,t$", pos="left", gap=0, size="footnotesize", color="muted")
