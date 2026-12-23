"""A2, Chapter 9, fig:exh-lab-heaps. The mean counts of 20 molecules for the three speeds, from all throws that can happen."""

from _a2_09 import FULL, PROTON, STRUT, counts, figure, page, tint

SPEEDS = (("slow: 1 of 16", 1 / 16, (8.4, 3.2, 8.4)), ("middle: 1 of 4", 1 / 4, (5.6, 8.9, 5.6)), ("fast: 1 of 2", 1 / 2, (2.9, 14.2, 2.9)))
HEAPS = [[20 * p for p in counts(q)] for _, q, _ in SPEEDS]
for heap, (_, _, want) in zip(HEAPS, SPEEDS, strict=True):
    assert abs(sum(heap) - 20) < 1e-9 and all(abs(sum(heap[3 * i:3 * i + 3]) - w) < 0.051 for i, w in enumerate(want))


@figure("a2-09-lab-heaps", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three rows of bars above the numbers 0 to 8. Slow: high bars at 0 and 8, about six each, and low ones between. Middle: a flat hill with all bars between about "
            "one and a half and three. Fast: one heap with its top of about five at 4 and nearly nothing at 0 and 8.")
def heaps(c):
    page(c, FULL, 2.4)
    unit = 3.6 / max(max(h) for h in HEAPS)
    for k, (head, _, _) in enumerate(SPEEDS):
        x0 = 0.75 + 4.35 * k
        c.segment((x0, 1.2), (x0 + 3.9, 1.2), color="ink", width=0.7)
        c.text((x0 + 1.95, 5.5), STRUT + head)
        for m, v in enumerate(HEAPS[k]):
            x = x0 + 0.22 + 0.4325 * m
            c.polygon([(x - 0.17, 1.2), (x + 0.17, 1.2), (x + 0.17, 1.2 + unit * v), (x - 0.17, 1.2 + unit * v)], color=PROTON, fill=tint(PROTON, 0.6), width=0.8)
            c.text((x, 0.88), str(m), color="mutedtext")
        for v in (0, 2, 4, 6):
            c.segment((x0 - 0.08, 1.2 + unit * v), (x0, 1.2 + unit * v), color="ink", width=0.7)
            if k == 0:
                c.text((x0 - 0.2, 1.2 + unit * v), str(v), pos="left", gap=0, color="mutedtext")
        c.segment((x0, 1.2), (x0, 1.2 + unit * 6.4), color="ink", width=0.7)
    c.text((0.15, 5.05), STRUT + "molecules", pos="right", gap=0, color="mutedtext")
    c.text((6.9, 0.32), STRUT + "count of R in eight moments")
