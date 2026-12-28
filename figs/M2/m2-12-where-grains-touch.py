"""Two powders in a heap. Each grain rests on others, and the contacts of two different kinds are marked."""

from _m2_making import *

W, LOW, TOP = 13.0, 0.95, 4.95


def heap(seed=11):
    """Round grains that fall one after the other to the lowest place where they touch two others, or a wall."""
    rnd = random.Random(seed)
    out = []
    x = 0.25
    while x < W + 0.1:
        r = rnd.uniform(0.38, 0.62)
        if x + 2 * r > W + 0.3:
            break
        out.append((x + r, LOW + r, r))
        x += 2 * r + rnd.uniform(0.05, 0.22)
    for _ in range(200):
        r, best = rnd.uniform(0.38, 0.62), None
        for i, (x0, y0, r0) in enumerate(out):
            for x1, y1, r1 in out[:i]:
                a, b, d = r0 + r, r1 + r, math.hypot(x1 - x0, y1 - y0)
                if d > a + b or d < 1e-9:
                    continue
                u = (a * a - b * b + d * d) / (2 * d)
                h = math.sqrt(max(a * a - u * u, 0))
                for s in (1, -1):
                    p = x0 + (x1 - x0) * u / d - s * h * (y1 - y0) / d, y0 + (y1 - y0) * u / d + s * h * (x1 - x0) / d
                    if not (0.25 + r <= p[0] <= W + 0.2 - r and p[1] >= LOW + r):
                        continue
                    if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= r + q[2] - 1e-6 for q in out) and (best is None or p[1] < best[1]):
                        best = (*p, r)
        if best is None or best[1] + r > TOP:
            break
        out.append(best)
    return out


@figure("m2-12-where-grains-touch", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="A heap of about 45 grains with flat sides, brown ones of magnesium oxide and blue ones of aluminium oxide, in no order. Each grain touches its neighbours only at points. The points where a brown and a blue grain touch have a red mark. Between the grains there are wide gaps with air.")
def touch(c):
    page(c, FULL, 2.15)
    grains = heap()
    rnd = random.Random(3)
    kinds = [rnd.random() < 0.5 for _ in grains]
    marks, points = [], {k: [] for k in range(len(grains))}
    for i, (x0, y0, r0) in enumerate(grains):
        for j, (x1, y1, r1) in enumerate(grains[:i]):
            if math.hypot(x1 - x0, y1 - y0) < r0 + r1 + 1e-3:
                p = x0 + (x1 - x0) * r0 / (r0 + r1), y0 + (y1 - y0) * r0 / (r0 + r1)
                points[i].append(p)
                points[j].append(p)
                if kinds[i] != kinds[j]:
                    marks.append(p)
        if abs(y0 - r0 - LOW) < 1e-6:
            points[i].append((x0, LOW))
    c.segment((0.1, LOW), (13.3, LOW), color=EDGE, width=1.4)
    for k, (x, y, r) in enumerate(grains):
        grain(c, x, y, r, MGO if kinds[k] else ALO, seed=k + 1, n=12, points=points[k])
    for p in marks:
        c.circle(p, 0.11, fill=ROSE, color=ROSE, width=0.6)
    for x, ink, t in ((0.4, MGO, r"$\mathrm{MgO}$"), (2.5, ALO, r"$\mathrm{Al_2O_3}$")):
        c.circle((x, 0.45), 0.17, fill=tint(ink, 0.78), color=ink, width=1.0)
        c.text((x + 0.32, 0.45), t, pos="right", gap=0)
    c.circle((5.0, 0.45), 0.11, fill=ROSE, color=ROSE, width=0.6)
    words(c, 5.25, 0.45, "two kinds touch", "right")
    note(c, 13.3, 0.45, "flat model, laid by a program")
