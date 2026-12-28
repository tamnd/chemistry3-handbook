"""P1, The kit and the safety page, fig:p1-kit-matrix. Which home lab uses which thing, and how much the volume uses in all.

The amounts are the sums over the lab blocks of the chapters (_p1_00.py), rounded up, for one run of each lab. Things that are used
again count once: the coins, the clay and the candle."""

import math

from _p1_00 import materials

from chb.figlib import FULL, figure, tint

ROWS = [("coin", "coins of one kind"), ("toothpicks", "toothpicks"), ("paper-bag", "paper bags"), ("baking-soda", "baking soda"),
        ("salt", "table salt"), ("sugar", "sugar"), ("vegetable-oil", "cooking oil"), ("candle", "candle"),
        ("citric-acid", "citric acid"), ("washing-soda", "washing soda"), ("epsom-salt", "Epsom salt"),
        ("rubbing-alcohol", "rubbing alcohol, 70\\%"), ("syringe", "syringes, no needle"), ("clay", "modelling clay"),
        ("balloon", "balloons")]
KEEP = {"coin", "clay", "candle"}            # used again, so the largest amount counts
REST = {"safety-glasses", "gloves", "pocket-scale", "pencil-lead", "battery-9-v", "battery-1-5-v", "copper-strip", "resistor",
        "led", "diffraction-film", "old-disc", "multimeter"}
STUFF = materials()
assert set(STUFF) == REST | {key for key, _ in ROWS}, set(STUFF) ^ (REST | {key for key, _ in ROWS})
UNITS = {"piece": "", "pieces": ""}


def total(key: str) -> str:
    """The sum over the labs, rounded up to 5 above 20 and to 1 below."""
    values = [v for v, _ in STUFF[key].values()]
    unit = next(iter(STUFF[key].values()))[1]
    amount = max(values) if key in KEEP else sum(values)
    step = 5 if amount > 20 else 1
    return f"{math.ceil(round(amount / step, 6)) * step} {UNITS.get(unit, unit)}".strip()


assert sorted(STUFF["multimeter"]) == sorted(STUFF["battery-9-v"]) == [2]
MORE = [("pocket scale", sorted(STUFF["pocket-scale"])), ("kitchen scale", [2, 13]), ("meter and 9 V battery", sorted(STUFF["battery-9-v"])),
        ("1.5 V cells, LED, copper", sorted(STUFF["copper-strip"])), ("film for the spectrum", sorted(STUFF["diffraction-film"]))]
TABLE = [(name, sorted(STUFF[key]), total(key)) for key, name in ROWS] + [(name, chs, "") for name, chs in MORE]

ALT = ("A table of dots with twenty things of the kit against the fourteen chapters, and the amount for the whole volume. Coins "
       "serve in four chapters and modelling clay in three. The labs of Chapters 7 and 12 need nothing of the list.")

DX, DY = 0.5, 0.41


@figure("p1-00-kit-matrix", size=(FULL, 3.5), aspect="auto", kind="map", alt=ALT)
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), str(ch), size="small")
    c.text((7.5 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), "all labs", pos="right", size="small", color="muted", gap=0)
    for i, (name, chs, much) in enumerate(TABLE):
        y = -(i + 0.7) * DY
        if i % 2 == 0:
            c.polygon([(-4.3, y - DY / 2), (9.2, y - DY / 2), (9.2, y + DY / 2), (-4.3, y + DY / 2)], fill=tint("accent", 0.93),
                      color=None)
        c.text((0.1, y), name, pos="left", size="small", gap=0)
        if much:
            c.text((15 * DX, y), much, pos="right", size="small", gap=0)
        for ch in range(1, 15):
            c.point((ch * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
    c.view(-4.4, 9.3, -(len(TABLE) + 0.3) * DY, 0.75)
