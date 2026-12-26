"""T1, Chapter 11, the opening. One loop as a drawing, as a table of rounds, and as the point where two lines cross."""

from _t1 import arrow, page, tint, words
from _t1_02 import card
from _t1_05 import curve, joint, plot
from _t1_11 import END, REACT, ROUND, block, grid, rounds, stairs

from chb.figlib import FULL, figure

H = 2.7
R = [v[0] for v in rounds(40)]


@figure("t1-11-three-views-loop-again", size=(FULL, H), kind="three-views",
        alt="Three panels of the ammonia loop. As a drawing: mix, react, part and split with an arrow that runs back. As a table: the reactants that come back are 77, 137, 184, 221 and 250 mol in rounds 1 to 5, and 351 mol at the end. As two lines: a staircase climbs between them to the point where they cross, at 351 mol.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.1, 4.7, "as a drawing"), (4.9, 8.4, "as a table"), (8.6, 13.36, "as two lines")):
        card(c, x0, 0.15, x1, 6.7, t)
    y = 3.3
    arrow(c, [(0.25, y), (0.78, y)])
    joint(c, 0.95, y)
    arrow(c, [(1.12, y), (1.45, y)])
    block(c, 1.95, y, "react", 1.0, 0.8)
    arrow(c, [(2.45, y), (2.75, y)])
    block(c, 3.2, y, "part", 0.9, 0.8)
    arrow(c, [(3.65, y), (3.88, y)])
    joint(c, 4.03, y, r=0.15)
    arrow(c, [(4.18, y), (4.6, y)], "gone")
    arrow(c, [(3.2, y - 0.4), (3.2, y - 1.3)], colour="#0F766E")
    arrow(c, [(4.03, y + 0.15), (4.03, y + 1.5), (0.95, y + 1.5), (0.95, y + 0.17)], "round")
    words(c, 2.45, y + 1.85, "comes back", colour=ROUND)
    words(c, 2.4, 0.9, ["where does it", "begin?"], colour="mutedtext")
    rows = [[str(k), f"{R[k]:.0f}"] for k in range(1, 6)] + [["...", "..."], ["end", f"{END[0]:.0f}"]]
    grid(c, 5.15, 6.0, (1.3, 1.7), 0.58, rows, ["round", "back, mol"], {1: REACT}, {(6, 1): REACT})
    at = plot(c, (9.55, 1.25, 12.75, 4.9), (0, 450), (0, 450), (0, 200, 400), (0, 200, 400), "guess, mol", "back, mol")
    curve(c, at, lambda x: x, 0, 450, colour="muted", width=1.2, dash="dashed")
    curve(c, at, lambda x: 0.78 * (99 + x), 0, 450, colour=REACT, width=1.8)
    stairs(c, at, lambda x: 0.78 * (99 + x), 0, 14)
    c.circle(at(351, 351), 0.1, color=ROUND, width=1.4, fill=tint(ROUND, 0.4), layer=3)
