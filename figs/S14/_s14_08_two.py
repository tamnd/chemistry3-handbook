"""The two solids of exr:met-two-layers, before and after the push by one place."""

from _s14_08 import FILL, NOTE, POOL, PUSH, STRUT, core, electron, ion, page, ring, spread

D, N = 0.95, 5


def draw(c, after, high):
    page(c, 5.3, high)
    for x0, metal, name in ((0.75, False, "A"), (7.55, True, "B")):
        y0, up = 1.55, D * after
        lift = 0.4 if after and not metal else 0.0
        low = [(x0 + D * j, y0) for j in range(N)]
        top = [(x0 + up + D * j, y0 + D + lift) for j in range(N)]
        if metal:
            c.path([(x0 - 0.45, y0 - 0.45), (x0 + D * (N - 1) + 0.45, y0 - 0.45), (x0 + D * (N - 1) + 0.45, y0 + 0.5 * D), (x0 + D * (N - 1) + 0.45 + up, y0 + 0.5 * D),
                    (x0 + D * (N - 1) + 0.45 + up, y0 + D + 0.45), (x0 - 0.45 + up, y0 + D + 0.45), (x0 - 0.45 + up, y0 + 0.5 * D), (x0 - 0.45, y0 + 0.5 * D)],
                   closed=True, fill=POOL, color=None, layer=FILL)
            for places, y1, y2, s in ((low, y0 - 0.32, y0 + 0.5 * D - 0.1, 0), (top, y0 + 0.5 * D + 0.1, y0 + D + 0.32, up)):
                for p in spread(N, (x0 - 0.36 + s, y1, x0 + D * (N - 1) + 0.36 + s, y2), places, 0.27, 0.1, seed=12 + int(s > 0) + (y1 > y0) * 5, gap=0.2):
                    electron(c, *p, 0.1)
        for i, row in enumerate((low, top)):
            for j, p in enumerate(row):
                if metal:
                    core(c, p, r=0.27)
                else:
                    plus = (i + j) % 2 == 0
                    ion(c, *p, plus, 0.3 if plus else 0.42)
        if after:
            mark = top[1]
            ring(c, mark, 0.35 if metal else 0.38, NOTE)
            if not metal:
                for j in range(1, N):
                    x, m = x0 + D * (j + 0.5), y0 + (D + lift) / 2
                    for s in (-1, 1):
                        if j < N - 1 or s < 2:
                            c.arrow((x, m + 0.05 * s), (x, m + 0.42 * s), color=PUSH, width=1.5)
        else:
            c.arrow((x0 + 1.0, y0 + D + 0.75), (x0 + 1.0 + D, y0 + D + 0.75), color=PUSH, width=2.2)
        c.text((x0 + D * (N - 1) / 2 + up / 2, 0.42), STRUT + name + ("" if not after else ": breaks" if not metal else ": bends"))
