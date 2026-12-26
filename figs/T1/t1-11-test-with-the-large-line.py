"""T1, Chapter 11, Section 3. The table after 20 rounds, held against the line round the whole plant."""

from _t1 import GONE, arrow, dotted_box, page, tint, words
from _t1_05 import block, joint
from _t1_11 import ARGON, NH3, REACT, RED, rounds

from chb.figlib import FULL, figure

H = 3.2
R, G = rounds(19)[-1]
BEHIND = (0.8 * (99 + R), 1 + G)
USED, GO = 0.2 * (99 + R), [v / 40 for v in BEHIND]
assert round(BEHIND[1], 1) == 15.9 and round(GO[1], 2) == 0.40 and round(1 - GO[1], 2) == 0.60
assert round(USED, 1) == 89.4 and round(GO[0], 1) == 8.9 and round(99 - USED - GO[0], 1) == 0.7


@figure("t1-11-test-with-the-large-line", size=(FULL, H), kind="drawing",
        alt="On the left the plant as a small loop, with a dotted line round all of it. 99 mol of reactants and 1.00 mol of argon come in. On the right a small account. Reactants: 99.0 in, 89.4 used up, 8.9 out, 0.7 missing. Argon: 1.00 in, 0.40 out, 0.60 missing.")
def way(c):
    page(c, FULL, H)
    y = 4.6
    arrow(c, [(0.2, y), (1.85, y)])
    joint(c, 2.0, y)
    arrow(c, [(2.17, y), (2.6, y)])
    block(c, 3.2, y, "react", 1.2, 0.85)
    arrow(c, [(3.8, y), (4.2, y)])
    block(c, 4.75, y, "part", 1.1, 0.85)
    joint(c, 5.75, y)
    arrow(c, [(5.3, y), (5.58, y)])
    arrow(c, [(5.75, y + 0.17), (5.75, y + 1.2), (2.0, y + 1.2), (2.0, y + 0.17)], "round")
    arrow(c, [(5.92, y), (7.5, y)], "gone")
    arrow(c, [(4.75, y - 0.43), (4.75, 1.7)], colour=NH3)
    dotted_box(c, 1.5, 3.1, 6.3, 6.5)
    words(c, 0.75, y + 0.95, "99.0", colour=REACT)
    words(c, 0.75, y + 0.5, "1.00", colour=ARGON)
    words(c, 7.05, y + 0.95, f"{GO[0]:.1f}", colour=REACT)
    words(c, 7.05, y + 0.5, f"{GO[1]:.2f}", colour=ARGON)
    words(c, 7.05, y - 0.5, "purge", colour=GONE)
    words(c, 4.6, 2.35, ["ammonia"], pos="left", gap=0, colour=NH3)
    words(c, 3.9, 7.1, "the table after 20 rounds", colour="mutedtext")
    # the account
    for x, name, colour, rows, miss, k in ((9.4, "reactants", REACT, (("in", "99.0"), ("used up", f"{USED:.1f}"), ("out", f"{GO[0]:.1f}")), "0.7", 0.0),
                                           (12.05, "argon", ARGON, (("in", "1.00"), ("used up", "0"), ("out", f"{GO[1]:.2f}")), "0.60", 1.0)):
        words(c, x, 6.9, name, colour=colour)
        for i, (_, v) in enumerate(rows):
            words(c, x, 6.1 - 0.75 * i, v)
        c.segment((x - 0.8, 4.1), (x + 0.8, 4.1), width=1.0)
        c.rounded_rect(x - 0.62, 3.2, x + 0.62, 3.8, 0.1, color=RED, width=0.6 + k, fill=tint(RED, 0.95 - 0.2 * k))
        words(c, x, 3.5, miss, colour=RED)
    for i, t in enumerate(("in", "used up", "out")):
        words(c, 10.75, 6.1 - 0.75 * i, t, colour="mutedtext")
    words(c, 10.75, 3.5, "missing", colour=RED)
    words(c, 9.4, 2.5, ["small, for", "99 mol"], colour="mutedtext")
    words(c, 12.05, 2.5, ["more than half", "of what came in"], colour="mutedtext")
    words(c, 6.7, 0.7, "a steady plant has nothing missing", colour=RED)
