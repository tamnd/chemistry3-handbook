"""E3, Chapter 11, fig:hur-ladder. Three ladders with the lowest values for growth."""

from _e3_11 import ACID, COLD, FULL, GREY, INK, LIMITS, WATER, figure, page, spread, words


@figure("e3-11-ladder-of-limits", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three ladders. Water activity: S. aureus 0.83, Listeria 0.92, C. botulinum 0.935, Salmonella 0.94, E. coli 0.95, "
            "Campylobacter 0.987. pH: Salmonella 3.7, S. aureus and E. coli 4.0, Listeria 4.4, C. botulinum 4.6, Campylobacter 4.9. "
            "Temperature: Listeria minus 0.4 degrees, Salmonella 5.2, E. coli 6.5, S. aureus 7, C. botulinum 10, Campylobacter 30.")
def ladder(c):
    page(c, FULL, 3.0)
    lo, hi = 0.6, 6.3
    for k, (name, a, b, color, form) in enumerate((("water activity", 0.82, 1.0, WATER, "{:g}"), ("pH", 3.5, 5.1, ACID, "{:.1f}"), ("temperature in °C", -2.0, 32.0, COLD, "{:g}"))):
        x = 1.35 + 4.5 * k
        words(c, x + 1.2, 7.1, rf"\textbf{{{name}}}", color=color)
        for s in (-0.22, 0.22):
            c.segment((x + s, lo - 0.25), (x + s, hi + 0.25), color=color, width=2.0)
        rows = sorted((v[k], n) for n, v in LIMITS.items())
        ys = [lo + (hi - lo) * (v - a) / (b - a) for v, _ in rows]
        at = spread(ys, 0.47)
        lift = max(0.0, 0.45 - at[0])
        done = set()
        for (v, n), y, q in zip(rows, ys, [t + lift for t in at], strict=True):
            c.segment((x - 0.22, y), (x + 0.22, y), color=color, width=1.8)
            c.path([(x + 0.27, y), (x + 0.42, y), (x + 0.6, q), (x + 0.7, q)], color=GREY, width=0.7)
            words(c, x + 0.76, q, rf"\textit{{{n}}}", pos="right", color=INK)
            if v not in done:
                twins = [t + lift for (u, _), t in zip(rows, at, strict=True) if u == v]
                q = sum(twins) / len(twins)
                c.path([(x - 0.27, y), (x - 0.36, y), (x - 0.44, q), (x - 0.5, q)], color=GREY, width=0.5)
                words(c, x - 0.52, q, form.format(v).replace("-", "−"), pos="left", size="small")
            done.add(v)
