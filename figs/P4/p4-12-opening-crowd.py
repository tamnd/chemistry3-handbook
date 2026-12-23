"""P4, Chapter 12, fig:cro-opening. A square full of people from above, with two friends and the way of one of them."""

import heapq

from _p4_12 import A_COL, B_COL, FULL, UNDER, crowd, math, np, page, partner, tint

from chb.figlib import figure

R = 0.2
W, H = 13.46, 8.2
START, GOAL = (1.0, 1.3), (12.2, 6.9)
STOPS = [START, (3.6, 3.6), (2.6, 6.1), (5.6, 6.9), (6.9, 3.9), (5.4, 1.4), (9.0, 1.9), (9.6, 5.2), (11.9, 4.0), GOAL]
CLOTHES = ("#64748B", "#94A3B8", "#A8A29E", "#CBD5E1", "#78716C")


def through(heads, p, q, h=0.08):
    """The easiest way from p to q on a fine net: a place near a head costs much."""
    nx, ny = int(W / h), int(H / h)
    gx, gy = np.meshgrid((np.arange(nx) + 0.5) * h, (np.arange(ny) + 0.5) * h, indexing="ij")
    near = np.full(gx.shape, 9.0)
    for a in heads:
        near = np.minimum(near, np.hypot(gx - a[0], gy - a[1]))
    cost = 1 + 60 * np.clip(1.25 * R - near, 0, None) ** 2 / R**2
    s, g = (tuple(int(v / h) for v in u) for u in (p, q))
    best, back, todo = {s: 0.0}, {}, [(0.0, s)]
    while todo:
        d, u = heapq.heappop(todo)
        if u == g:
            break
        if d > best[u]:
            continue
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                v = (u[0] + i, u[1] + j)
                if (i or j) and 0 <= v[0] < nx and 0 <= v[1] < ny:
                    e = d + math.hypot(i, j) * cost[v]
                    if e < best.get(v, 1e9):
                        best[v], back[v] = e, u
                        heapq.heappush(todo, (e, v))
    out = [g]
    while out[-1] != s:
        out.append(back[out[-1]])
    return [((i + 0.5) * h, (j + 0.5) * h) for i, j in reversed(out)]


@figure("p4-12-opening-crowd", size=(FULL, 3.25), kind="drawing",
        alt="A square from above, full of grey circles that nearly touch each other. A blue circle stands at the lower left and a rose circle at the "
            "upper right. A thin line leaves the blue one, winds between the grey circles in wide bends, and ends at the rose one.")
def opening(c):
    page(c, FULL, 3.25)
    heads = crowd((0.1, 0.05, W - 0.1, H), R, fixed=[(*START, 1.5 * R), (*GOAL, 1.5 * R)], seed=12, spread=1.2, shake=0.9, rounds=250)
    rng = np.random.default_rng(3)
    for x, y in heads:
        colour = CLOTHES[int(rng.integers(len(CLOTHES)))]
        c.circle((x, y), R * 0.94, color=colour, fill=tint(colour, 0.6), width=0.6, layer=UNDER)
    path = []
    for p, q in zip(STOPS, STOPS[1:], strict=False):
        path += through(heads, p, q)
    path = np.array(path)
    k = np.ones(7) / 7
    soft = np.column_stack([np.convolve(np.pad(path[:, i], 3, mode="edge"), k, mode="valid") for i in (0, 1)])
    c.path(soft[::2], color="white", width=3.0)
    c.path(soft[::2], color=A_COL, width=1.3)
    partner(c, *START, "A", 1.4 * R, letter=False)
    partner(c, *GOAL, "B", 1.4 * R, letter=False)
    assert len(heads) > 250 and A_COL != B_COL
