"""F4, Chapter 13, fig:wor-board. The board of the milestone: 60 rows, four fields, one of them given."""

from _f4_world import COUNT, GIVEN, MARK, NO_LINE, STRUT, page, tint

from chb.figlib import FULL, figure

FIELDS = tuple(GIVEN)
ROW = {n: f for f, rows in GIVEN.items() for n in rows}


@figure("f4-13-milestone-board", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A board with the numbers 1 to 60 in four blocks of fifteen. Each number has four fields: N for name, F for formula, D for "
            "drawing and L for line. One field of each row is dark. Of the dark fields fifteen are names, fifteen formulas, fifteen "
            "drawings and fifteen lines. The line field of the rows 7, 11, 21, 22, 23 and 24 has a dash.")
def milestone_board(c):
    page(c, FULL, 2.95)
    w, h = 0.6, 0.41
    for b in range(4):
        x0 = 0.65 + 3.4 * b
        for k, f in enumerate(FIELDS):
            c.text((x0 + w * (k + 0.5), 7.1), STRUT + rf"\textbf{{{f[0].upper()}}}", color=MARK)
        for r in range(15):
            n, y = 15 * b + r + 1, 6.4 - 0.45 * r
            c.text((x0 - 0.12, y + h / 2), STRUT + str(n), pos="left", gap=0, color="mutedtext")
            for k, f in enumerate(FIELDS):
                x, given = x0 + w * k, ROW[n] == f
                c.polygon([(x, y), (x + w - 0.05, y), (x + w - 0.05, y + h), (x, y + h)], fill=COUNT if given else tint(MARK, 0.93),
                          color=COUNT if given else "muted", width=0.6)
                if f == "line" and n in NO_LINE:
                    c.segment((x + 0.15, y + h / 2), (x + w - 0.2, y + h / 2), color="ink", width=1.4)
