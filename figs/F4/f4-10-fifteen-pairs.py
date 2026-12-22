"""F4, Chapter 10, fig:rin-fifteen-pairs. All ways to put two equal groups on six corners, in heaps."""

from chb.figlib import FULL, figure

from _f4_ring import COUNT, MARK, PLUS, corner, page, ring, tint, ways

HEAPS = {}
for heap in ways("XX"):
    a, b = (k for k in range(6) if heap[0][k])
    HEAPS[min(b - a, 6 - b + a)] = heap
assert {k: len(h) for k, h in HEAPS.items()} == {1: 6, 2: 6, 3: 3} and sum(len(h) for h in HEAPS.values()) == 15
BOX = {1: (0.12, 5.02, "ortho", COUNT), 2: (5.17, 10.07, "meta", MARK), 3: (10.22, 13.34, "para", PLUS)}


@figure("f4-10-fifteen-pairs", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Fifteen small hexagons, each with two filled dots at two of its corners, in three boxes. Ortho has 6 drawings, meta has "
            "6 and para has 3.")
def fifteen_pairs(c):
    page(c, FULL, 1.95)
    for steps, heap in HEAPS.items():
        x0, x1, word, colour = BOX[steps]
        c.rounded_rect(x0, 0.1, x1, 4.85, 0.12, fill=tint(colour, 0.93), color=colour, width=0.8)
        c.text(((x0 + x1) / 2, 4.42), rf"\strut \textbf{{{word}}}: {len(heap)}", color=colour)
        cols = 3 if len(heap) == 6 else 2
        for k, w in enumerate(heap):
            step = (x1 - x0) / cols
            x = x0 + step * (k % cols + 0.5) if k < 2 or cols == 3 else (x0 + x1) / 2
            lean = sum(corner((0, 0), i, 0.12)[0] for i in range(6) if w[i])
            ring(c, (x - lean, 3.1 - 1.9 * (k // cols)), 0.4, {i: "X" for i in range(6) if w[i]}, size=0.12, stub=0.17, letters=False,
                 colours={"X": colour})
