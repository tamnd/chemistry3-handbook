"""F6, Chapter 11, fig:irb-lab-radium. The sheet of the lab: the table of the seven weighings and an empty graph."""

from _f6_11 import CREAM, FULL, GREY, Graph, INK, SOURCE, WOOD, bold, figure, page, rect, say

ROWS = ("1, I", "1, II", "1, III", "1, IV", "2, I", "2, II", "2, III")
M1 = 286.4 * 0.1150 / 0.1130 - 70.8


@figure("f6-11-lab-radium-sheet", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Left: a table with the rows 1 I to 1 IV and 2 I to 2 III and the columns r, a, M of mine and M printed. The first row is filled in: 0.1150, 0.1130, 220.7 and 220.7. The others are empty. Right: an empty graph with the strength of the rays from 0 to 8000 on the lower axis and M from 130 to 150 on the side.")
def sheet(c):
    page(c, FULL, 2.85)
    rect(c, 0.05, 0.3, 6.65, 6.95, WOOD, CREAM, 1.0)
    cols = (0.75, 2.1, 3.35, 4.6, 5.9)
    for x, w in zip(cols, ("portion", "r", "a", "my M", "printed")):
        say(c, x, 6.5, bold(w))
    for k, name in enumerate(ROWS):
        y = 5.7 - 0.8 * k
        c.segment((0.1, y + 0.4), (6.6, y + 0.4), color="#D9C3A0", width=0.7)
        say(c, cols[0], y, name)
        for x, w in zip(cols[1:], ("0.1150", "0.1130", f"{M1:.1f}", "220.7")):
            if k == 0:
                say(c, x, y, w, color=SOURCE)
            else:
                c.segment((x - 0.45, y - 0.2), (x + 0.45, y - 0.2), color="#B9A27C", width=0.7)
    g = Graph(c, (7.85, 1.35, 13.2, 6.3), (0, 8000), (130, 150))
    for v in range(0, 8001, 500):
        c.segment((g.x(v), 1.35), (g.x(v), 6.3), color="#E1E6EE", width=0.5)
    for v in range(130, 151):
        c.segment((7.85, g.y(v)), (13.2, g.y(v)), color="#E1E6EE", width=0.5)
    g.frame((130, 135, 140, 145, 150), (0, 2000, 4000, 6000, 8000), grid=False)
    say(c, 7.5, 6.7, "M", color=GREY)
    say(c, 10.5, 0.45, "rays, with uranium as 1", color=GREY)
