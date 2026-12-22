"""F4, Chapter 10, fig:rin-heaps. The twenty rings with X at the top in ten heaps, and the heaps that join when X and Y are the same group."""

from chb.figlib import FULL, figure

from _f4_ring import COUNT, MARK, PLUS, page, ring, tint, ways

HEAPS = [[w for w in h if w[0] == "X"] for h in ways("XYZ")]
assert len(HEAPS) == 10 and all(len(h) == 2 for h in HEAPS)


def pattern(w):
    """The lowest numbers of the three corners with a group, for example (1, 2, 4)."""
    on = [k for k in range(6) if w[k]]
    return min(tuple(sorted((s * (k - a)) % 6 + 1 for k in on)) for a in on for s in (1, -1))


def joined(w):
    """The heap that a ring belongs to when X and Y are one group."""
    v = ["X" if k == "Y" else k for k in w]
    return max(tuple(u[(i + t) % 6] for i in range(6)) for u in (v, v[::-1]) for t in range(6))


FRAMES = {}
for heap in HEAPS:
    FRAMES.setdefault(pattern(heap[0]), {}).setdefault(joined(heap[0]), []).append(heap)
SIZES = {p: sorted((len(f) for f in frames.values()), reverse=True) for p, frames in FRAMES.items()}
assert SIZES == {(1, 2, 3): [2, 1], (1, 2, 4): [2, 2, 2], (1, 3, 5): [1]}
ROWS = (((1, 2, 3), 0.15, 4.0, COUNT), ((1, 3, 5), 9.4, 4.0, PLUS), ((1, 2, 4), 0.15, 0.1, MARK))
STEP = 2.08


@figure("f4-10-disc-heaps", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Ten hexagons with X, Y and Z at three corners, one for each heap. Three have the groups at 1, 2, 3, six at 1, 2, 4, and one at 1, 3, 5. "
            "Frames join the heaps that become one when X and Y are the same group: a frame of two and a frame of one for 1, 2, 3, three "
            "frames of two for 1, 2, 4, and a frame of one for 1, 3, 5. That makes six frames.")
def disc_heaps(c):
    page(c, FULL, 3.0)
    for places, x, y, colour in ROWS:
        c.text((x + 0.05, y + 3.2), rf"\strut \textbf{{groups at {', '.join(map(str, places))}}}", pos="right", gap=0, color=colour)
        for heaps in sorted(FRAMES[places].values(), key=len, reverse=True):
            w = STEP * len(heaps)
            c.rounded_rect(x, y, x + w, y + 2.8, 0.12, fill=tint(colour, 0.92), color=colour, width=0.8)
            for k, heap in enumerate(heaps):
                marks = {i: g for i, g in enumerate(heap[0]) if g}
                ring(c, (x + STEP * (k + 0.5), y + 1.65), 0.48, marks, size=0.18, stub=0.17)
            c.text((x + w / 2, y + 0.32), rf"\strut {2 * len(heaps)} rings", color="mutedtext")
            x += w + 0.25
