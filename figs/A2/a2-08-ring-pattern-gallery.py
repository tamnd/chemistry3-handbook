"""A2, Chapter 8, fig:cpl-ring-gallery. Six rings with two and three groups, and their signals, solved with all states."""

from _a2_08 import FULL, GREY, PROTON, STRUT, drawn, figure, math, page, solved

HZ, BOND = 0.0455, 0.36                            # centimetres for one hertz and for one bond
STEP = {1: 8, 2: 2, 3: 0}
# the groups at their places, and the distance of each hydrogen from the middle in hertz
ROWS = (({1: "X", 2: "Y"}, {3: 74, 5: 25, 4: -25, 6: -74}), ({1: "X", 3: "Y"}, {2: 74, 4: 25, 5: -25, 6: -74}), ({1: "X", 4: "Y"}, {2: 50, 6: 50, 3: -50, 5: -50}),
        ({1: "X", 2: "Y", 3: "Z"}, {4: 60, 5: 0, 6: -60}), ({1: "X", 2: "Y", 4: "Z"}, {3: 60, 5: 0, 6: -60}), ({1: "X", 3: "Y", 5: "Z"}, {2: 60, 4: 0, 6: -60}))


@figure("a2-08-ring-pattern-gallery", size=(FULL, 3.6), aspect="auto", kind="spectrum",
        alt="Six rows, each with a ring and its computed signal. Two groups on 1 and 2: four signals of several lines. On 1 and 3: one narrow line and three wide signals. On 1 and "
            "4: two doublets. Three groups on 1, 2, 3: doublet, triplet, doublet. On 1, 2, 4: a narrow, a double and a wide doublet. On 1, 3, 5: three narrow lines.")
def gallery(c):
    page(c, FULL, 3.6)
    for k, (groups, places) in enumerate(ROWS):
        y = 8.38 - 1.5 * k
        way = lambda n: (math.cos(math.radians(240 - 60 * n)), math.sin(math.radians(240 - 60 * n)))
        spot = lambda n, r, y=y: (2.6 + r * way(n)[0], y + r * way(n)[1])
        for n in range(1, 7):
            c.segment(spot(n, BOND), spot(n % 6 + 1, BOND), color="ink", width=1.2)
            if n % 2:
                c.segment(tuple(0.86 * p + 0.14 * q for p, q in zip(spot(n, 0.27), spot(n % 6 + 1, 0.27), strict=True)),
                          tuple(0.14 * p + 0.86 * q for p, q in zip(spot(n, 0.27), spot(n % 6 + 1, 0.27), strict=True)), color="ink", width=1.0)
            if n in groups:
                c.segment(spot(n, BOND), spot(n, BOND + 0.13), color="ink", width=1.2)
                c.text(spot(n, BOND + 0.28), STRUT + groups[n], size="small")
            else:
                c.text(spot(n, BOND + 0.17), STRUT + str(n), size="footnotesize", color=PROTON)
        c.text((0.1, y), STRUT + ", ".join(map(str, groups)), color=GREY, pos="right", gap=0)
        ns = sorted(places)
        far = {(i, j): STEP[min((b - a) % 6, (a - b) % 6)] for i, a in enumerate(ns) for j, b in enumerate(ns) if i < j}
        near = {}
        for at, h in solved([places[n] for n in ns], far):
            near[round(at, 1)] = near.get(round(at, 1), 0) + h
        y0 = y - 0.62
        c.segment((4.1, y0), (13.3, y0), color="ink", width=0.6)
        drawn(c, lambda f: 8.7 - f * HZ, y0, 0.98, sorted(near.items()), -100, 100, 0.8, None, PROTON, 0.9)
        seen = {}
        for n, f in places.items():
            seen.setdefault(f, []).append(str(n))
        for f, names in seen.items():
            c.text((8.7 - f * HZ, y0 + 1.16), STRUT + ", ".join(names), size="footnotesize", color=PROTON)
