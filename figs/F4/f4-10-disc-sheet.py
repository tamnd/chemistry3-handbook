"""F4, Chapter 10, fig:rin-discs. The twenty rings with X at the top, one for each pair of places of Y and Z."""

from chb.figlib import FULL, figure

from _f4_ring import GROUPS, MARK, page, ring

PLACES = range(2, 7)
SHEET = {(y, z): {0: "X", y - 1: "Y", z - 1: "Z"} for y in PLACES for z in PLACES if y != z}
assert len(SHEET) == 20 and all(len(m) == 3 for m in SHEET.values())


@figure("f4-10-disc-sheet", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A table of small hexagons with five rows and five columns. Each hexagon has X at the top corner. In the rows Y is at place 2, 3, 4, 5 "
            "and 6, counted with the clock from the top. In the columns Z is at place 2, 3, 4, 5 and 6. The five fields of the diagonal are "
            "empty, so there are twenty hexagons.")
def disc_sheet(c):
    page(c, FULL, 3.6)
    at = {p: (2.85 + 2.3 * k, 7.72 - 1.7 * k) for k, p in enumerate(PLACES)}
    for p, (x, y) in at.items():
        c.text((x, 8.85), rf"\strut Z at {p}", color=GROUPS["Z"])
        c.text((0.9, y), rf"\strut Y at {p}", color=GROUPS["Y"])
        c.segment((x - 0.25, y), (x + 0.25, y), color="muted", width=0.8)
    for (y, z), marks in SHEET.items():
        ring(c, (at[z][0], at[y][1]), 0.4, marks, size=0.16, stub=0.15)
    c.segment((1.65, 0.1), (1.65, 8.6), color=MARK, width=0.5)
    c.segment((0.2, 8.6), (13.3, 8.6), color=MARK, width=0.5)
