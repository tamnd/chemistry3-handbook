"""F7, Chapter 14, fig:flx-same-table. The twelve moves of ammonia with its umbrella beside the classes of the flat shape."""

from _f7_14 import HEAD, MIRROR, ROWS, TURN, group, move, page, row, square, tint, words

from chb.figlib import FULL, figure

NAMES = (("E",), ("(123)", "(132)"), ("(12)", "(13)", "(23)"), ("star",), ("(123)*", "(132)*"), ("(12)*", "(13)*", "(23)*"))


@figure("f7-14-same-table-as-d3h", size=(FULL, 3.4), kind="drawing",
        alt="The table of characters of D3h with a second line of heads. E stands over E, (123) and (132) over the two turns C3, (12), (13) and (23) over the three half turns C2, the star over the mirror sigma h, (123) star and (132) star over the two S3, and (12) star, (13) star and (23) star over the three mirrors sigma v. The row A1 prime is marked as the sum, and A2 double prime as the difference.")
def table2(c):
    page(c, FULL, 3.4)
    assert [n for n, _ in HEAD["D3h"]] == [len(n) for n in NAMES]
    x0, dx, top = 2.0, 1.62, 6.55
    for k, names in enumerate(NAMES):
        x = x0 + dx * k
        if k % 2:
            square(c, (x - dx / 2, 0.35), (x + dx / 2, 8.4), color=None, fill=tint(TURN, 0.94))
        words(c, (x, 7.6), names, color=MIRROR if k > 2 else TURN if k else "ink")
        many, name = HEAD["D3h"][k]
        c.label((x, top - 0.35), move(name, many), pos="center")
    c.text((0.78, 7.6), "ammonia", size="small")
    c.label((0.6, top - 0.35), group("D3h"), pos="center")
    for y, thick in ((top + 0.02, 0.8), (top - 0.72, 1.0), (0.35, 1.0)):
        c.segment((0.1, y), (x0 + 5.5 * dx, y), width=thick)
    for j, (r, line) in enumerate(ROWS["D3h"].items()):
        y = top - 1.2 - 0.87 * j
        mine = {"A1'": "the sum", "A2''": "the difference"}.get(r)
        if mine:
            square(c, (0.1, y - 0.38), (13.3, y + 0.38), color=TURN, width=1.3)
            words(c, (12.2, y), (mine,), color=TURN)
        c.label((0.6, y), row(r), pos="center")
        for k, v in enumerate(line):
            c.label((x0 + dx * k, y), str(v), pos="center")
