"""T1, Chapter 11, Section 1. The count for the ammonia plant: 18 numbers that nobody knows, and 18 equations."""

from _t1 import page, tint, words
from _t1_05 import S
from _t1_11 import NH3, REACT, ROUND

from chb.figlib import FULL, figure

H = 3.35
GAS = {"N2": "N₂", "H2": "H₂", "Ar": "Ar", "NH3": "NH₃"}
KNOW = [[bool(S[n].get(g)) for g in GAS] for n in range(2, 8)]
# box: (a balance for each substance that runs through it, rules of its own)
RULES = {"mix": (3, 0), "react": (4, 1), "part": (4, 0), "split": (3, 3)}
unknown = sum(map(sum, KNOW)) + 1
assert unknown == 18 == sum(a + b for a, b in RULES.values())


def cell(c, x, y, colour, s=0.36):
    c.path([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.6))


@figure("t1-11-count-of-the-whole", size=(FULL, H), kind="drawing",
        alt="Left: a square for each unknown number. Streams 2, 5, 6 and 7 have three squares, for N2, H2 and Ar. Stream 3 has four, with NH3. Stream 4 has one, NH3. With one more square for how much reacts these are 18. Right: a square for each equation. Mix 3, react 4 and one rule, part 4, split 3 and three rules: 18.")
def way(c):
    page(c, FULL, H)
    words(c, 3.0, 8.1, "what nobody knows yet")
    words(c, 9.95, 8.1, "what we can write down")
    c.segment((6.35, 0.3), (6.35, 8.2), color="light", width=0.8)
    for j, g in enumerate(GAS.values()):
        words(c, 2.35 + 0.8 * j, 7.35, g, colour="mutedtext")
    for i, row in enumerate(KNOW):
        y = 6.7 - 0.72 * i
        words(c, 0.4, y, f"stream {i + 2}", pos="right", gap=0)
        for j, v in enumerate(row):
            if v:
                cell(c, 2.35 + 0.8 * j, y, REACT)
    words(c, 0.4, 2.38, "how much reacts", pos="right", gap=0)
    cell(c, 4.75, 2.38, REACT)
    words(c, 2.95, 0.95, f"{unknown - 1} + 1 = {unknown} numbers", colour=REACT)
    words(c, 8.75, 7.35, "balances", colour=NH3)
    words(c, 11.6, 7.35, "rules of the box", colour=ROUND)
    for i, (name, (a, b)) in enumerate(RULES.items()):
        y = 6.6 - 1.25 * i
        words(c, 6.75, y, name, pos="right", gap=0)
        for k in range(a):
            cell(c, 8.15 + 0.5 * k, y, NH3)
        for k in range(b):
            cell(c, 10.9 + 0.5 * k, y, ROUND)
    words(c, 11.6, 4.75, "a fifth reacts", colour="mutedtext")
    words(c, 11.4, 2.05, ["a fortieth leaves,", "the mixture stays the same"], colour="mutedtext")
    words(c, 9.95, 0.95, "14 + 4 = 18 equations", colour=NH3)
