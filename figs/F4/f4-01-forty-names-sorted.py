"""F4, Chapter 1, fig:nam-forty-sorted. Forty old names of 1787 in six drawers, as squares with their numbers. The names are
those of data/F4/methode-1787, and the program checks the counts that the text gives. The sorting is our judgement."""

import csv
from collections import Counter
from pathlib import Path

from _f4_names import COUNT, MARK, MINUS, PLUS, STRUT, page, tint
from chb.figlib import FULL, figure

DRAWERS = {"taste": (37,),
           "look": (1, 2, 3, 4, 5, 7, 8, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 39, 40),
           "place": (3, 30, 31, 34, 36, 40),
           "planet": (6, 7, 8, 11, 20, 24, 29, 33, 37, 38),
           "person": (19, 25, 28, 32, 35),
           "content": (1, 2, 6, 10, 12, 13, 14, 15, 17, 21, 23, 24, 27, 38)}
COLOURS = {"taste": MINUS, "look": "#6D28D9", "place": COUNT, "planet": PLUS, "person": "#57534E", "content": MARK}
TIMES = Counter(n for numbers in DRAWERS.values() for n in numbers)
with open(Path(__file__).resolve().parents[2] / "data" / "F4" / "methode-1787" / "extract" / "pairs.csv", newline="", encoding="utf-8") as f:
    ROWS = {int(r["number"]): r for r in csv.DictReader(f)}

assert [len(v) for v in DRAWERS.values()] == [1, 25, 6, 10, 5, 14] and sum(TIMES.values()) == 61
assert sum(k == 2 for k in TIMES.values()) == 22 and max(TIMES.values()) == 2
assert [ROWS[n]["old_name"] for n in ROWS if n not in TIMES] == ["Eau forte"]
assert len(set(DRAWERS["content"]) | set(DRAWERS["planet"])) == 21
assert len({r["new_name"] for r in ROWS.values()}) == 33
assert [sum(word in r["new_name"] for r in ROWS.values()) for word in ("uriat", "Acétite", "Prussiate")] == [11, 3, 1]

SIDE, LEFT, HIGH = 0.68, 2.0, 2.4


@figure("f4-01-forty-names-sorted", size=(FULL, HIGH), aspect="auto", kind="graph",
        alt="Six rows of numbered squares, one square for each old name. Taste has 1 square, look 25 in two lines, place 6, planet 10, "
            "person 5 and content 14. Name 9, eau forte, stands apart, in no drawer.")
def forty_names_sorted(c):
    page(c, FULL, HIGH)
    y = 2.54 * HIGH - 0.75
    for name, numbers in DRAWERS.items():
        colour = COLOURS[name]
        lines = [numbers[k:k + 15] for k in range(0, len(numbers), 15)]
        c.text((LEFT - 0.75, y + SIDE / 2), STRUT + name, pos="left", gap=0)
        c.text((LEFT - 0.3, y + SIDE / 2), STRUT + str(len(numbers)), color=colour)
        for line in lines:
            for k, n in enumerate(line):
                x = LEFT + 0.1 + k * (SIDE + 0.05)
                pale = TIMES[n] == 2
                c.rounded_rect(x, y, x + SIDE, y + SIDE - 0.05, 0.06, width=0.8, color=colour, fill=tint(colour, 0.9 if pale else 0.55))
                c.text((x + SIDE / 2, y + SIDE / 2 - 0.025), STRUT + str(n))
            y -= SIDE
        y -= 0.16
    x, y = 11.2, 2.45
    c.rounded_rect(x, y, x + SIDE, y + SIDE - 0.05, 0.06, width=0.8, color="muted", fill="white")
    c.text((x + SIDE / 2, y + SIDE / 2 - 0.025), STRUT + "9")
    c.text((x + SIDE / 2, y + 0.95), STRUT + "in no drawer", color="mutedtext")
