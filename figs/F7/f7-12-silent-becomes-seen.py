"""F7, Chapter 12, fig:brk-silent. The six places of sulfur hexafluoride, and what becomes of them when one ligand is another one."""

from _f7_12 import DARK, GREY, OTHER_EDGE, ROWS, SIX, TURN, page, paint, row, six, tie, vibrations, way
from _f7_groups import OCTAHEDRON, held

from chb.figlib import FULL, figure

ROW = ("A1g", "Eg", "T2g", "T1u", "T1u", "T2u")


@figure("f7-12-silent-becomes-seen", size=(FULL, 3.55), kind="drawing",
        alt="Left the six places of sulfur hexafluoride: A1g, Eg, T2g, T1u, T1u and T2u. Only the two T1u have a filled mark. Lines lead to the right to the rows in C4v: A1; A1 and B1; B2 and E; A1 and E; A1 and E; B1 and E. Filled marks stand at the four A1 and the four E, open marks at B1 twice and at B2. The E from T2u is filled, though T2u was open.")
def seen(c):
    page(c, FULL, 3.55)
    count = vibrations("Oh", OCTAHEDRON)
    assert sorted(ROW) == sorted(r for r, n in count.items() for _ in range(n))
    arrows = {g: {r for r, names in held(g).items() if set(names) & {"x", "y", "z"}} for g in ("Oh", "C4v")}

    def dot(x, y, on):
        c.circle((x, y), 0.15, fill=TURN if on else "white", color=TURN if on else GREY, width=1.3)
    y, total = 7.95, {}
    for r in ROW:
        parts = [(s, n) for s, n in way("Oh", r, "C4v").items()]
        assert sum(ROWS["C4v"][s][0] for s, _ in parts) == ROWS["Oh"][r][0]
        ys = [y - 0.62 * k for k in range(len(parts))]
        mid = sum(ys) / len(ys)
        new = OTHER_EDGE if r == "T2u" else DARK
        c.label((4.3, mid), row(r), pos="left", gap=0, color=new)
        dot(4.65, mid, r in arrows["Oh"])
        for (s, _), yy in zip(parts, ys, strict=True):
            tie(c, (4.85, mid), (8.4, yy), dash="solid")
            dot(8.65, yy, s in arrows["C4v"])
            c.label((8.95, yy), row(s), pos="right", gap=0, color=new)
            total[s in arrows["C4v"]] = total.get(s in arrows["C4v"], 0) + 1
        y = ys[-1] - 0.79
    assert total == {True: 8, False: 3}
    paint(six(c, (28, 20, 1.15, (1.7, 5.0)), SIX, r=0.17))
    paint(six(c, (28, 20, 1.15, (11.9, 5.0)), SIX, r=0.17, other=(0,)))
    c.text((1.7, 3.0), "2 infrared bands", size="small", color=TURN, tick=True)
    c.text((11.9, 3.0), "up to 8", size="small", color=TURN, tick=True)
