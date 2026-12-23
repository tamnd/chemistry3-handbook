"""Q1, Chapter 2, fig:box-pencil-table. Row 4 of the table of ex:box-pencil, taken apart."""

from _q1_02 import FILL, INK, KINETIC, MOST, PLUS, TOTAL, WALL, page, pencil, text, tint

from chb.figlib import figure

H = 2.9
E = 0.27
XS, YS = pencil(E)
ADD = [(0.5 if i == 0 else 1) * 26.25 * 0.0025 * (0 - E) * h for i, h in enumerate(YS[:6])]
CHANGE = [b - a for a, b in zip(YS, YS[1:])]
assert [f"{h:.4f}" for h in YS[3:6]] == ["0.9212", "0.8614", "0.7863"]
assert [f"{h:.4f}" for h in ADD[3:6]] == ["-0.0163", "-0.0153", "-0.0139"]
assert [f"{h:.4f}" for h in CHANGE[3:6]] == ["-0.0598", "-0.0751", "-0.0890"]
COLS = (1.0, 4.1, 7.2, 10.6)


@figure("q1-02-pencil-table", size=(MOST, H), kind="drawing",
        alt="Rows 3, 4 and 5 of the table. Row 4 is marked. Its height 0.8614 is 0.9212 minus 0.0598, both from row 3. From the height comes minus 0.0153, added by the bend. With it the change of row 3 becomes minus "
            "0.0751. Arrows go from the height and the change of row 4 to the height 0.7863 of row 5.")
def table(c):
    page(c, MOST, H)
    rows = {3: 5.05, 4: 3.15, 5: 1.25}
    for x, t in zip(COLS, ("step", "height", "added by the bend", "new change")):
        text(c, x, 6.55, t, INK)
    c.segment((0.3, 6.15), (11.9, 6.15), color=WALL, width=0.6)
    c.path([(0.3, 2.7), (11.9, 2.7), (11.9, 3.6), (0.3, 3.6)], closed=True, color=None, fill=tint(PLUS, 0.88), layer=FILL)
    num = lambda v: f"${v:.4f}$"
    for i, y in rows.items():
        text(c, COLS[0], y, str(i), INK)
        for x, v, col in ((COLS[1], YS[i], PLUS), (COLS[2], ADD[i], KINETIC), (COLS[3], CHANGE[i], TOTAL)):
            text(c, x, y, num(v), col, size="normalsize")
    a, b, z = rows[3], rows[4], rows[5]
    for top, low in ((a, b), (b, z)):
        c.arrow((COLS[1], top - 0.32), (COLS[1], low + 0.34), color=PLUS, width=1.2)
        c.arrow((COLS[3] - 0.75, top - 0.3), (COLS[1] + 0.8, low + 0.34), color=TOTAL, width=1.2)
    c.arrow((COLS[3], a - 0.32), (COLS[3], b + 0.34), color=TOTAL, width=1.2)
    c.arrow((COLS[1] + 0.85, b), (COLS[2] - 0.95, b), color=KINETIC, width=1.2)
    c.arrow((COLS[2] + 0.95, b), (COLS[3] - 0.95, b), color=KINETIC, width=1.2)
    text(c, 5.55, b, r"$\times(-0.0177)$", KINETIC, "below", gap=4)
