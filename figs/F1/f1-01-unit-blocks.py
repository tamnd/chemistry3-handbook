"""F1, Chapter 1, fig:uni-unit-blocks. Six quantities as stacks of blocks: units above the line and units below it."""

from collections import Counter

from chb.figlib import FULL, figure

BASE = {"m": "#2F6690", "s": "#B3471B", "kg": "#0F6868", "mol": "#6B4C8A"}
STACKS = [("speed", ["m"], ["s"]), ("D", ["m", "m"], ["s"]), ("volume", ["m"] * 3, []), ("pressure", ["kg"], ["m", "s", "s"]),
          ("energy", ["kg", "m", "m"], ["s", "s"]), ("concentration", ["mol"], ["m"] * 3)]


def powers(name):
    up, down = next((u, d) for n, u, d in STACKS if n == name)
    p = Counter(up)
    p.subtract(Counter(down))
    return {k: v for k, v in p.items() if v}


joined = Counter(powers("pressure"))
joined.update(powers("volume"))
assert {k: v for k, v in joined.items() if v} == powers("energy")      # pressure times volume is an energy


@figure("f1-01-unit-blocks", size=(FULL, 2.55), kind="drawing",
        alt="Six stacks of blocks on a line. A block above the line is a factor on top, a block under it a factor below. Speed: one metre "
            "above, one second below. D: two metres above, one second below. Volume: three metres above. Pressure: one kilogram above, one "
            "metre and two seconds below. Energy: one kilogram and two metres above, two seconds below. Concentration: one mole above, "
            "three metres below.")
def unit_blocks(c):
    c.fixed = 1.0
    w, h = 1.05, 0.62
    c.segment((0, 0), (13.3, 0), color="ink", width=1.4)
    for i, (name, up, down) in enumerate(STACKS):
        x = 1.1 + 2.22 * i
        for sign, units in ((1, up), (-1, down)):
            for k, unit in enumerate(units):
                y = sign * (0.1 + h * (k + 0.5))
                c.polygon([(x - w / 2, y - h / 2 + 0.03), (x + w / 2, y - h / 2 + 0.03), (x + w / 2, y + h / 2 - 0.03), (x - w / 2, y + h / 2 - 0.03)],
                          fill=BASE[unit], color="none", width=0)
                c.text((x, y), unit, pos="center", color="white")
        c.text((x, 2.45), "$D$" if name == "D" else name, pos="center")
