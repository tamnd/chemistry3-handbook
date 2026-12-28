"""O1, The kit and the safety page, fig:o1-kit-matrix. Which home lab uses which thing, and how much the volume uses in all.

The amounts are the sums over the lab blocks of the chapters (_o1_00.py), rounded up, for one run of each lab."""

import math

from _o1 import STRUT
from _o1_00 import materials

from chb.figlib import FULL, figure, tint

ROWS = [("clay", "modelling clay"), ("toothpicks", "toothpicks"), ("pipe-cleaner", "pipe cleaners"), ("dry-beans", "dry beans"),
        ("sugar", "sugar"), ("salt", "table salt"), ("butter", "butter"), ("vegetable-oil", "vegetable oil"), ("carrot", "carrot"),
        ("turmeric", "turmeric"), ("vinegar", "vinegar, 5\\%"), ("fruit", "a lemon"), ("soap", "plain hand soap"),
        ("coffee-filter", "coffee filters"), ("rubber-band", "rubber bands"), ("paper-bag", "paper bag, plastic jar"),
        ("polarising-film", "polarising film"), ("measuring-jug", "measuring jug"), ("safety-glasses", "safety glasses")]
REST = {"water", "warm-water", "scissors", "plastic-jar"}
USED_AGAIN = {"safety-glasses", "measuring-jug", "polarising-film"}
STUFF = materials()
assert set(STUFF) == REST | {key for key, _ in ROWS}, set(STUFF) ^ (REST | {key for key, _ in ROWS})
CHAPTERS = [1, 2, 4, 5, 6, 7, 10, 11, 12]


def total(key: str) -> str:
    """The sum over the labs, rounded up to 5 above 20 and to 1 below. What is used again counts once, with the largest number."""
    values = [v for v, _ in STUFF[key].values()]
    unit = next(iter(STUFF[key].values()))[1]
    amount = max(values) if key in USED_AGAIN else sum(values)
    step = 5 if amount > 20 else 1
    return f"{math.ceil(round(amount / step, 6)) * step} {'' if unit.startswith('piece') else unit}".strip()


MORE = [("kitchen scale", [6, 12]), ("phone or tablet on its battery", [6]), ("paper and scissors", sorted({10} | set(STUFF["scissors"])))]
assert list(STUFF["paper-bag"]) == list(STUFF["plastic-jar"]) == [12] and total("paper-bag") == total("plastic-jar") == "1"
TABLE = [(name, sorted(STUFF[key]), "1 each" if key == "paper-bag" else total(key)) for key, name in ROWS] + [(name, chs, "") for name, chs in MORE]
assert {ch for _, chs, _ in TABLE for ch in chs} == set(CHAPTERS)
DX, DY = 0.72, 0.41


@figure("o1-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A table of dots with twenty-two things of the kit against the nine chapters that have a home lab, and the amount for the whole volume. "
            f"Clay serves in Chapters 1 and 5, {total('clay')} in all, vegetable oil in 2 and 11, the kitchen scale in 6 and 12. Safety glasses "
            "serve in all chapters but 7 and 10. Most other things serve in one chapter only.")
def matrix(c):
    end = (len(CHAPTERS) + 0.6) * DX
    for i, ch in enumerate(CHAPTERS):
        c.text(((i + 1) * DX, 0.1), STRUT + str(ch), size="small")
    c.text((5 * DX, 0.52), STRUT + "chapter", size="small", color="muted")
    c.text((end, 0.1), STRUT + "all labs", pos="right", size="small", color="muted", gap=0)
    for i, (name, chs, much) in enumerate(TABLE):
        y = -(i + 0.7) * DY
        if i % 2 == 0:
            c.polygon([(-4.9, y - DY / 2), (8.7, y - DY / 2), (8.7, y + DY / 2), (-4.9, y + DY / 2)], fill=tint("accent", 0.93), color=None)
        c.text((0.1, y), STRUT + name, pos="left", size="small", gap=0)
        if much:
            c.text((end, y), STRUT + much, pos="right", size="small", gap=0)
        for k, ch in enumerate(CHAPTERS):
            c.point(((k + 1) * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
    c.view(-5.0, 8.8, -(len(TABLE) + 0.3) * DY, 0.75)
