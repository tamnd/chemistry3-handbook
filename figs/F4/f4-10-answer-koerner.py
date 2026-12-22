"""F4, Chapter 10, fig:rin-answer-koerner. Where a third group can go on the ortho, the meta and the para form."""

from _f4_ring import COUNT, MARK, MINUS, PLUS, STRUT, corner, page, ring, tint
from chb.figlib import FULL, figure

FORMS = (("ortho", (0, 1), "1,2"), ("meta", (0, 2), "1,3"), ("para", (0, 3), "1,4"))
INKS = {"a": MARK, "b": MINUS, "c": PLUS}


def kinds(spots):
    """The free corners in heaps: two are alike when a turn or a flip that keeps the two X brings one to the other."""
    moves = [tuple((s * k + t) % 6 for k in range(6)) for s in (1, -1) for t in range(6)]
    keep = [m for m in moves if {m[s] for s in spots} == set(spots)]
    heaps = []
    for k in range(6):
        if k not in spots and not any(k in h for h in heaps):
            heaps.append(sorted({m[k] for m in keep}))
    return heaps


def product(three):
    """The lowest set of places for three groups at the corners."""
    return min(tuple(sorted((s * (k - f)) % 6 + 1 for k in three)) for f in three for s in (1, -1))


HEAPS = {name: kinds(spots) for name, spots, _ in FORMS}
assert [len(h) for h in HEAPS.values()] == [2, 3, 1]
SETS = {name: [product((*spots, h[0])) for h in HEAPS[name]] for name, spots, _ in FORMS}
assert {k: set(v) for k, v in SETS.items()} == {"ortho": {(1, 2, 3), (1, 2, 4)}, "meta": {(1, 2, 3), (1, 2, 4), (1, 3, 5)}, "para": {(1, 2, 4)}}


@figure("f4-10-answer-koerner", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three hexagons with two groups X. Ortho: the free corners are of two kinds, two corners a and two corners b, for 1,2,3 and 1,2,4. "
            "Meta: three kinds, a one corner, b two corners, c one corner, for 1,2,3 and 1,2,4 and 1,3,5. Para: four corners of one kind, a, "
            "for 1,2,4.")
def answer_koerner(c):
    page(c, FULL, 2.3)
    for i, (name, spots, _) in enumerate(FORMS):
        p = (2.35 + 4.4 * i, 3.75)
        heaps = sorted(zip(SETS[name], HEAPS[name], strict=True))
        ring(c, p, 0.8, dict.fromkeys(spots, "X"), stub=0.3)
        for (_, heap), (letter, ink) in zip(heaps, INKS.items(), strict=False):
            for k in heap:
                q = corner(p, k, 1.12)
                c.circle(q, 0.17, n=40, fill=tint(ink, 0.82), color=ink, width=0.8)
                c.label(q, rf"\mathbf{{{letter}}}", pos="center", size="scriptsize", color=ink)
        n = len(heaps)
        c.text((p[0], 1.75), rf"{STRUT}\textbf{{{name}}}: {n} {'kind' if n == 1 else 'kinds'}", color=COUNT)
        for (places, _), (letter, ink), dx in zip(heaps, INKS.items(), {1: (0,), 2: (-0.75, 0.75), 3: (-1.35, 0, 1.35)}[n], strict=False):
            c.text((p[0] + dx, 1.15), rf"{STRUT}\textbf{{{letter}}}", color=ink)
            c.label((p[0] + dx, 0.6), r"\text{" + ",".join(map(str, places)) + "}", pos="center", color=ink)
