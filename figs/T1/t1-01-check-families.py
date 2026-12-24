"""T1, Chapter 1, a check question. Eight boxes without a verb."""

from _t1 import ENERGY, page, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.55
BOXES = [(["sack below"], ["sack above"], None), (["cold water"], ["hot water"], "in"), (["flour", "water", "salt"], ["dough"], None),
         (["cloudy water"], ["clear water", "mud"], None), (["milk", "culture"], ["yoghurt"], None), (["wet sand"], ["steam", "dry sand"], "in"),
         (["wood", "air"], ["smoke", "ash"], "out"), (["warm milk"], ["cold milk"], "out")]


@figure("t1-01-check-families", size=(FULL, H), kind="drawing",
        alt="Eight numbered boxes without a verb. 1: a sack below, a sack above. 2: cold water and heat, hot water. 3: flour, water and salt, dough. 4: cloudy water, clear water and mud. 5: milk and a culture, yoghurt. 6: wet sand and heat, steam and dry sand. 7: wood and air, smoke and ash, and heat comes out. 8: warm milk, cold milk, and heat comes out.")
def way(c):
    page(c, FULL, H)
    for k, (ins, outs, heat) in enumerate(BOXES):
        x, y = 3.35 + 6.75 * (k % 2), 8.3 - 2.25 * (k // 2)
        s = Sheet(c)
        s.unit("b", x, y, str(k + 1), w=1.0, h=1.1)
        for side, names in ((-1, ins), (1, outs)):
            n = len(names)
            for i, t in enumerate(names):
                d = 0.0 if n == 1 else 0.4 - (0.8 / (n - 1)) * i
                a = (x + side * 1.3, y + d)
                if side < 0:
                    s.go(None, a, "b", enter=d)
                else:
                    s.go(None, "b", a, leave=d)
                words(c, x + side * 1.38, y + d, t, pos="left" if side < 0 else "right", gap=1.5)
        if heat == "in":
            s.go(None, (x, y - 1.35), "b", into="bottom", kind="energy")
        if heat == "out":
            s.go(None, "b", (x, y - 1.35), out="bottom", kind="energy")
        if heat:
            words(c, x + 0.2, y - 1.05, "heat", pos="right", colour=ENERGY)
