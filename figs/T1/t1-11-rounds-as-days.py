"""T1, Chapter 11, Section 2. A round of the pencil beside a round of the gas: alike from an empty loop, and at the end."""

from _t1 import GREY, MARK, page, tint, words
from _t1_02 import card
from _t1_11 import NH3, REACT, RED, ROUND, rounds

from chb.figlib import FULL, figure

H = 3.3
EMPTY = [f"{v[0]:.0f}" for v in rounds(3)[1:]]
FULLER = [f"{v[0]:.0f}" for v in rounds(3, (800, 100))[1:]]
assert EMPTY == ["77", "137", "184"] and FULLER == ["701", "624", "564"]


def pencil(c, x, y):
    c.path([(x, y), (x + 0.16, y + 0.3), (x + 1.1, y + 0.98), (x + 1.28, y + 0.74), (x + 0.33, y + 0.07)], closed=True, color="ink", width=0.9, fill=tint("#D97706", 0.4), layer=MARK)
    c.path([(x, y), (x + 0.16, y + 0.3), (x + 0.33, y + 0.07)], closed=True, color="ink", width=0.9, fill="white", layer=MARK)


@figure("t1-11-rounds-as-days", size=(FULL, H), kind="drawing",
        alt="Two columns, a round in the notebook and a round of the gas. From an empty loop both give 77, 137 and 184 mol of reactants in the first three rounds: alike. From 800 mol the notebook gives 701, 624 and 564 mol, and no plant has ever begun like this: not alike. At the end both stand at 351 mol: alike.")
def way(c):
    page(c, FULL, H)
    card(c, 2.75, 0.2, 7.45, 8.2)
    card(c, 7.65, 0.2, 12.35, 8.2)
    # the notebook and the pipe
    c.path([(3.35, 6.25), (4.65, 6.25), (4.65, 7.75), (3.35, 7.75)], closed=True, width=1.0, fill="white")
    for k in range(5):
        c.segment((3.5, 6.5 + 0.25 * k), (4.5, 6.5 + 0.25 * k), color="light", width=0.8)
    pencil(c, 4.35, 6.75)
    words(c, 6.35, 7.0, ["in the", "notebook"], colour=REACT)
    for w, ink in ((9.0, "ink"), (6.6, tint(GREY, 0.6))):
        c.path([(8.25, 6.4), (9.95, 6.4), (9.95, 7.6), (8.25, 7.6)], closed=True, color=ink, width=w)
    c.arrow((8.8, 7.6), (9.6, 7.6), color=ROUND, width=1.4)
    c.arrow((9.4, 6.4), (8.6, 6.4), color=ROUND, width=1.4)
    words(c, 11.25, 7.0, ["in the", "plant"], colour=ROUND)
    for y, name, left, right, same in ((4.9, ["from an", "empty loop"], EMPTY, EMPTY, True), (3.0, ["from", "800 mol"], FULLER, None, False), (1.15, ["at the", "end"], ["351"], ["351"], True)):
        words(c, 0.25, y + 0.2, [name[0]], pos="right", gap=0)
        words(c, 0.25, y - 0.2, [name[1]], pos="right", gap=0)
        words(c, 5.1, y, ",  ".join(left) + " mol")
        if right:
            words(c, 10.0, y, ",  ".join(right) + " mol")
        else:
            words(c, 10.0, y, ["no plant has ever", "begun like this"], colour="mutedtext")
        colour = NH3 if same else RED
        c.circle((12.9, y), 0.32, color=colour, width=1.3, fill=tint(colour, 0.85))
        words(c, 12.9, y, "=" if same else "≠", colour=colour)
    for y in (3.95, 2.05):
        c.segment((0.25, y), (13.2, y), color="light", width=0.8)
