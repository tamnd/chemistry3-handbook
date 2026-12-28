"""P2, The kit and the safety page, fig:p2-kit-matrix. Which home lab uses which thing, and how much the volume uses in all.

The amounts are the sums over the lab blocks of the chapters (_p2_00.py), rounded up, for one run of each lab."""

import math

from _p2_00 import TOOLS, materials

from chb.figlib import FULL, figure, tint

ROWS = [("baking-soda", "baking soda"), ("vinegar", "vinegar, 5\\%"), ("salt", "table salt"), ("red-cabbage", "red cabbage"),
        ("sparkling-water", "sparkling water"), ("starch", "starch"), ("yeast", "dry yeast"), ("citric-acid", "citric acid"),
        ("washing-soda", "washing soda"), ("epsom-salt", "Epsom salt"), ("hydrogen-peroxide", "hydrogen peroxide, 3\\%"),
        ("iodine-tincture", "iodine tincture, 2\\%"), ("vitamin-c", "vitamin C, 1000 mg"), ("food-colour", "food colour"),
        ("ph-paper", "pH paper"), ("syringe", "syringes, no needle")]
REST = {"warm-water", "ice", "fruit", "egg", "vegetable-oil", "steel-wool", "coffee-filter", "toothpicks", "gloves", "safety-glasses",
        "copper-strip", "zinc-strip", "led", "resistor", "pocket-scale", "multimeter"}
STUFF = materials()
assert set(STUFF) == REST | {key for key, _ in ROWS}, set(STUFF) ^ (REST | {key for key, _ in ROWS})
UNITS = {"piece": "", "pieces": "", "tablet": "tablets", "tablets": "tablets"}


def total(key: str) -> str:
    """The sum over the labs, rounded up to 5 above 20 and to 1 below. A syringe is washed and used again, so the largest counts."""
    values = [v for v, _ in STUFF[key].values()]
    unit = UNITS.get(next(iter(STUFF[key].values()))[1], next(iter(STUFF[key].values()))[1])
    amount = max(values) if key == "syringe" else sum(values)
    step = 5 if amount > 20 else 1
    return f"{math.ceil(round(amount / step, 6)) * step} {unit}".strip()


SCALE = [1, 2, 3, 4, 7, 8, 9, 10, 13]            # the labs that weigh with it
MORE = [("pocket scale", SCALE), ("thermometer", TOOLS["thermometer"]), ("phone with a camera", TOOLS["phone"]),
        ("copper and zinc strips", sorted(set(STUFF["copper-strip"]) | set(STUFF["zinc-strip"]))),
        ("multimeter, wires, LED, resistor", TOOLS["multimeter, wires with clips"])]
assert sorted(STUFF["multimeter"]) == TOOLS["multimeter, wires with clips"]
TABLE = [(name, sorted(STUFF[key]), total(key)) for key, name in ROWS] + [(name, chs, "") for name, chs in MORE]

ALT = ("A table of dots with twenty-one things of the kit against the thirteen chapters, and the amount for the whole volume. "
       "Baking soda and vinegar serve in the most chapters. The strips and the multimeter serve only in Chapters 11 and 12.")

DX, DY = 0.5, 0.41


@figure("p2-00-kit-matrix", size=(FULL, 3.6), aspect="auto", kind="map", alt=ALT)
def matrix(c):
    for ch in range(1, 14):
        c.text((ch * DX, 0.08), str(ch), size="small")
    c.text((7 * DX, 0.5), "chapter", size="small", color="muted")
    c.text((14 * DX, 0.08), "all labs", pos="right", size="small", color="muted", gap=0)
    for i, (name, chs, much) in enumerate(TABLE):
        y = -(i + 0.7) * DY
        if i % 2 == 0:
            c.polygon([(-4.7, y - DY / 2), (8.8, y - DY / 2), (8.8, y + DY / 2), (-4.7, y + DY / 2)], fill=tint("accent", 0.93),
                      color=None)
        c.text((0.1, y), name, pos="left", size="small", gap=0)
        if much:
            c.text((14 * DX, y), much, pos="right", size="small", gap=0)
        for ch in range(1, 14):
            c.point((ch * DX, y), color="accent" if ch in chs else "light", r=2.0 if ch in chs else 0.8)
    c.view(-4.8, 8.9, -(len(TABLE) + 0.3) * DY, 0.75)
