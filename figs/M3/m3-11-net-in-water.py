"""M3, Chapter 11, Section 11.3. Units meet, stay together, and one group reaches from wall to wall."""

# names
import math
import random

from _m3 import page, rect, says, words

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 2.1


@figure("m3-11-net-in-water", size=(FULL, H), kind="particles",
        alt="Three squares with the same number of small round units in a liquid. First they swim apart, then they form small groups, and in the third one connected net reaches from the left wall to the right one.")
def draw(c):
    page(c, FULL, H)
    S, y0, n, d = 3.6, 0.95, 90, 0.2
    r = random.Random(12)


    def spread():
        pts = []
        while len(pts) < n:
            p = (r.uniform(0.12, S - 0.12), r.uniform(0.12, S - 0.12))
            if all(math.dist(p, q) > 1.3 * d for q in pts):
                pts.append(p)
        return pts


    def grown(groups, straight):
        """Groups that grow by one unit at a time. straight keeps the direction of a chain."""
        pts, ends, group = [], [], []
        for g, (x, y, m, a) in enumerate(groups):
            new, k = [(x, y, a)], 0
            while len(new) < m and k < 9000:
                k += 1
                u, v, t = new[-1] if r.random() < straight else r.choice(new)
                t += r.gauss(0, 0.5) if r.random() < straight else r.choice((-1.2, 1.2))
                q = (u + d * math.cos(t), v + d * math.sin(t), t)
                if 0.1 < q[0] < S - 0.1 and 0.1 < q[1] < S - 0.1 and all(math.dist(q[:2], o[:2]) > 0.98 * d for o in new + pts if o != (u, v, t)):
                    new.append(q)
            pts += new
        return [p[:2] for p in pts]


    third = []                                              # a wide mesh of chains, unit after unit
    for a, b in (((0.12, 1.0), (1.3, 1.35)), ((1.3, 1.35), (2.2, 0.8)), ((2.2, 0.8), (3.48, 1.2)), ((1.3, 1.35), (1.05, 2.5)), ((1.05, 2.5), (0.12, 2.9)), ((1.05, 2.5), (2.3, 2.6)), ((2.3, 2.6), (2.75, 1.0)), ((2.3, 2.6), (3.48, 2.95)), ((1.05, 2.5), (1.3, 3.48)), ((2.2, 0.8), (2.0, 0.12)), ((0.7, 1.175), (0.6, 0.12)), ((2.3, 2.6), (2.35, 3.48))):
        m = math.ceil(math.dist(a, b) / (0.98 * d))
        for k in range(m + 1):
            t = k / m
            bend = 0.13 * math.sin(2 * math.pi * t)
            p = (a[0] + t * (b[0] - a[0]) - bend * (b[1] - a[1]), a[1] + t * (b[1] - a[1]) + bend * (b[0] - a[0]))
            if all(math.dist(p, q) > 0.5 * d for q in third):
                third.append(p)
    n = len(third)
    first = spread()
    second = grown([(x, y, m, r.uniform(0, 6)) for (x, y), m in zip([(0.6, 0.7), (1.8, 0.5), (3.0, 0.8), (0.7, 1.9), (1.9, 1.8), (3.0, 2.0), (0.8, 3.0), (2.0, 3.0), (3.0, 3.1)], [n // 9 + (1 if i < n % 9 else 0) for i in range(9)])], 0.55)
    if len(second) != n:
        raise ValueError(f"{len(second)} units and not {n}")
    for k, (pts, head) in enumerate(((first, "units that swim"), (second, "groups that grow"), (third, "one net from wall to wall"))):
        x0 = 0.35 + 4.55 * k
        rect(c, x0, y0, x0 + S, y0 + S, width=1.3, fill="#E0F0F7", layer=FILL)
        for x, y in pts:
            c.circle((x0 + x, y0 + y), 0.1, fill="#EAC899", color="#8A5A2B", width=0.7)
        rect(c, x0, y0, x0 + S, y0 + S, width=1.3, layer=MARK)
        words(c, x0 + S / 2, y0 + S + 0.32, head)
    says(c, 13.35, 0.4, f"model, {n} units in each picture")
