"""F7, Chapter 10, fig:cmb-no-energy. The same rows and the same lines with another order of the levels."""

from _f7_10 import MIRROR, TURN, page, shelf, small_row, tie

from chb.figlib import FULL, figure

INK = {"A1": TURN, "E": MIRROR}
ORDER = [{("A1", 2): 1.4, ("E", 1): 2.9, ("A1", 3): 4.0}, {("A1", 2): 1.4, ("A1", 3): 2.6, ("E", 1): 3.7}]


@figure("f7-10-symmetry-gives-no-energy", size=(FULL, 2.65), kind="drawing",
        alt="Two level diagrams for a pyramid. Both have the levels 2a1, 1e and 3a1 with eight electrons and lines between equal rows. In the first one 3a1 lies on top, and under it stands: measured for ammonia. In the second one the pair 1e lies on top, and under it stands: the table allows it, too.")
def two(c):
    page(c, FULL, 2.65)
    for k, levels in enumerate(ORDER):
        x = 0.35 + 6.9 * k
        left = {"A1": shelf(c, x + 0.5, 3.55, 0.8, small_row("A1"), side="left", color=INK["A1"])[1], "E": shelf(c, x + 0.5, 3.0, 0.8, small_row("E"), side="left", color=INK["E"], many=2)[1],
                "A": shelf(c, x + 0.5, 1.8, 0.8, small_row("A1"), side="left", color=INK["A1"])[1]}
        right = {"A1": shelf(c, x + 4.95, 2.35, 0.8, small_row("A1"), color=INK["A1"])[0], "E": shelf(c, x + 4.95, 3.3, 0.8, small_row("E"), color=INK["E"], many=2)[0]}
        for (r, n), h in levels.items():
            many = 2 if r == "E" else 1
            shelf(c, x + 2.25, h, 1.3, electrons=2 * many, many=many, color=INK[r])
            c.label((x + 3.65, h), small_row(r, n), pos="right", gap=0, size="small", color=INK[r])
            for key in ("A1", "A") if r == "A1" else ("E",):
                tie(c, left[key], (x + 2.15, h), color=INK[r], width=0.8)
            tie(c, (x + 4.3, h), right[r], color=INK[r], width=0.8)
        assert sum(2 * (2 if r == "E" else 1) for r, _ in levels) == 8
        c.text((x + 2.9, 5.4), "one order" if not k else "another order")
        c.text((x + 2.9, 0.4), "measured for ammonia" if not k else "the table allows it, too", size="small")
