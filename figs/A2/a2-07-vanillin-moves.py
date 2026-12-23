"""A2, Chapter 7, fig:shi-vanillin-moves. The five places of vanillin in DMSO and in water, records 597 and 343."""

from decimal import ROUND_HALF_UP, Decimal

from _a2_07 import ALIEN, AXIS, FULL, PROTON, STRUT, WIDE, Sheet, figure, page, shifts


WORDS = {}                                                   # 6.805 is 6.81, as in the table
for n in (597, 343):
    WORDS |= {r[0]: str(Decimal(str(r[0])).quantize(Decimal("0.01"), ROUND_HALF_UP)) for r in shifts(n)}


@figure("a2-07-vanillin-moves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two axes above each other, DMSO above and water below, from 10 to 3.5 ppm. Lines join the places of each hydrogen: 9.77 with 9.46, "
            "7.42 with 7.41, 7.39 with 7.30, 6.96 with 6.81, and 3.84 with 3.83. The first and the fourth line lean most.")
def moves(c):
    page(c, FULL, 2.6)
    a, b = ({r[2]: r[0] for r in shifts(n)} for n in (597, 343))
    top = Sheet(c, (0.4, WIDE - 0.4, 5.0, 6.0), 10.2, 3.4, "proton", (), "", mark=False)
    low = Sheet(c, (0.4, WIDE - 0.4, 1.6, 2.6), 10.2, 3.4, "proton", range(4, 11), "", mark=False)
    c.text((WIDE / 2, 0.45), STRUT + AXIS)
    assert set(a) == set(b) and len(a) == 5
    for atoms, v in a.items():
        w = b[atoms]
        ink = ALIEN if abs(v - w) > 0.12 else PROTON
        c.segment((top.x(v), 5.0), (low.x(w), 1.6), color=ink, width=2.0)
        for s, u, y in ((top, v, 5.0), (low, w, 1.6)):
            c.circle((s.x(u), y), 0.09, color=ink, fill=ink)
        near = {7.42: -0.5, 7.39: 0.15, 6.96: 0.2}.get(round(v, 2), 0)
        c.text((top.x(v) + near, 5.35), STRUT + WORDS[v], color=ink)
        side = {7.41: -0.42}.get(round(w, 2), 0.5)
        c.text((low.x(w) + side, 2.0), STRUT + WORDS[w], color=ink)
    c.text((WIDE - 0.4, 6.15), STRUT + "in DMSO", pos="left", gap=0)
    c.text((9.5, 2.0), STRUT + "in water, with a buffer")
