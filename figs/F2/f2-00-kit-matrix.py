"""F2, The kit and the safety page, fig:f2-kit-matrix. Which home lab uses which thing, and how much all labs use together.

The amounts are the sums over the lab blocks of the chapters (_f2_00.py), rounded up, for one run of each lab. A thing that is used again
counts once, with the largest number that one lab needs."""

import glob
import math
import os

from _f2_00 import CONTENT, materials

from chb.figlib import FULL, figure, tint

ROWS = [("salt", "table salt"), ("sugar", "sugar"), ("epsom-salt", "Epsom salt"), ("sand", "clean sand"), ("vegetable-oil", "vegetable oil"),
        ("food-colour", "food colour"), ("ice", "ice"), ("coffee-filter", "coffee filters, white"), ("gloves", "nitrile gloves"),
        ("paper-clips", "steel paper clips"), ("magnet", "large weak magnet"), ("coin", "coin"), ("syringe", "syringe, no needle"),
        ("measuring-jug", "measuring jug"), ("pocket-scale", "pocket scale, 0.01 g"), ("kitchen-scale", "kitchen scale, 1 g"), ("thermometer", "thermometer")]
AGAIN = {"paper-clips", "magnet", "coin", "syringe", "measuring-jug", "pocket-scale", "kitchen-scale", "thermometer"}
REST = {"warm-water", "safety-glasses", "plastic-dish"}
STUFF = materials()
# Things that a lab lists under "You need" and not in the head of its block: {name: {chapter: a phrase of the chapter that shows it}}.
MORE = {"kitchen-scale": {5: "| Kitchen scale | steps of 1 g", 6: "| Measuring jug, or a kitchen scale |", 8: "A kitchen scale or a jug with marks",
                          13: "| Kitchen scale | steps of 1 g"},
        "thermometer": {6: "| Kitchen thermometer with a display |", 10: "| Electronic kitchen thermometer, no glass one |"}, "measuring-jug": {5: "| Plastic jug for 500 mL or more |"}}
for key, where in MORE.items():
    for chapter, words in where.items():
        text = ""
        for path in glob.glob(os.path.join(CONTENT, f"{chapter:02d}-*", "*.md")):
            with open(path, encoding="utf-8") as file:
                text += file.read()
        assert words in text, (key, chapter)
        STUFF.setdefault(key, {}).setdefault(chapter, [(1.0, "piece")])
assert set(STUFF) == REST | {key for key, _ in ROWS}, set(STUFF) ^ (REST | {key for key, _ in ROWS})


def total(key: str) -> str:
    """The sum over the labs, rounded up to 5 above 20 and to 1 below."""
    every = [pair for labs in STUFF[key].values() for pair in labs]
    unit = every[0][1].replace("pieces", "").replace("piece", "")
    assert all(u.replace("pieces", "").replace("piece", "") == unit for _, u in every), key
    amount = max(v for v, _ in every) if key in AGAIN else sum(v for v, _ in every)
    step = 5 if amount > 20 else 1
    return f"{math.ceil(round(amount / step, 6)) * step} {unit}".strip()


TABLE = [(name, sorted(STUFF[key]), total(key)) for key, name in ROWS]
assert dict((n, t) for n, _, t in TABLE)["clean sand"] == "60 g"

ALT = ("A table of dots with seventeen things of the kit against the fourteen chapters, and the amount for all labs. Food colour and the "
       "measuring jug serve in the most chapters. Most dots stand under Chapter 7. Chapters 1, 2, 11, 13 and 14 have few or none. Chapter 10 has four: salt, ice, the pocket scale and the thermometer.")

DX, DY = 0.5, 0.44


@figure("f2-00-kit-matrix", size=(FULL, 3.0), aspect="auto", kind="map", alt=ALT)
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), str(ch), size="small")
    c.text((7.5 * DX, 0.55), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), "all labs", pos="right", size="small", color="muted", gap=0)
    for i, (name, chs, much) in enumerate(TABLE):
        y = -(i + 0.7) * DY
        if i % 2 == 0:
            c.polygon([(-4.0, y - DY / 2), (9.2, y - DY / 2), (9.2, y + DY / 2), (-4.0, y + DY / 2)], fill=tint("accent", 0.93), color=None)
        c.text((0.1, y), name, pos="left", size="small", gap=0)
        c.text((15 * DX, y), much, pos="right", size="small", gap=0)
        for ch in range(1, 15):
            c.point((ch * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
    c.view(-4.1, 9.3, -(len(TABLE) + 0.3) * DY, 0.8)
