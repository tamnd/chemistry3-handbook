"""Q2, Chapter 5, fig:sad-flat-start. Two starts of the same optimizer: in the plane, and 3 pm over it."""
from _q2_05 import FULL, GOOD, PASS, STRUT, ammonia, computed, figure, frame, lines, num, page, umbrella


@figure("q2-05-flat-start-stays-flat", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph of the height of the nitrogen atom against the step of an optimizer. One line stays at zero and ends after a few steps. The other one starts at 3 picometres, climbs to 59, comes back, goes up and down a little, and ends near 37. Right of it stand the two shapes at the end: a flat ammonia molecule below and a bent one above.")
def chart(c):
    page(c, FULL, 2.8)
    t = {s: [(int(r["step"]), float(r["height_pm"])) for r in ammonia("starts") if r["start"] == s] for s in ("flat", "3 pm")}
    assert max(h for _, h in t["flat"]) < 0.01 and t["3 pm"][-1][1] > 30
    assert 55 < max(h for _, h in t["3 pm"]) < 62
    n = max(t["3 pm"][-1][0], 10)
    x0, y0, x1, y1 = 1.1, 1.15, 9.2, 6.2
    f = frame(c, (0, n + 0.5), (0, 63), (x0, y0, x1, y1))
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for k in range(0, n + 1, 2 if n < 17 else 5):
        c.segment(f(k, 0), f(k, 0) + (0, 0.1), color="ink", width=0.8)
        c.text(f(k, 0) - (0, 0.3), str(k), size="footnotesize")
    for k in range(0, 61, 10):
        c.segment(f(0, k), f(0, k) + (0.1, 0), color="ink", width=0.8)
        c.text(f(0, k) - (0.12, 0), str(k), pos="left", gap=0, size="footnotesize")
    c.text(((x0 + x1) / 2, 0.35), STRUT + "step of the optimizer")
    c.text((x0 - 0.15, y1 + 0.4), STRUT + "height $h$, pm", pos="right", gap=0)
    for s, color in (("flat", PASS), ("3 pm", GOOD)):
        q = [f(*p) for p in t[s]]
        c.path(q, color=color, width=1.6)
        for p in q:
            computed(c, p, color, r=2.0)
    a, b = t["flat"][-1], t["3 pm"][-1]
    c.text(f(a[0], 0) + (0.35, 0.3), STRUT + "start in the plane", pos="right", gap=0, color=PASS)
    c.text(f(b[0], 20), STRUT + "start 3 pm over it", pos="left", gap=0, color=GOOD)
    umbrella(c, (11.4, 4.95), h=b[1], scale=0.013, rn=0.34, rh=0.25)
    umbrella(c, (11.4, 1.6), h=0.01, scale=0.013, rn=0.34, rh=0.25, bond=100)
    lines(c, 11.4, 6.5, f"{num(b[1], 1)} pm, a valley", color=GOOD)
    lines(c, 11.4, 2.55, "0.0 pm, the pass", color=PASS)
