"""T1, Chapter 1. Forty names of machines on five branches. The program counts them."""

from _t1 import ENERGY, MASS, MUD, ROUND, WATER, page, words
from _t1_ideas import box

from chb.figlib import FULL, figure

H = 3.6
TREE = (("move", MASS, ["pump", "belt", "fan", "compressor", "screw", "crane", "pipe", "lorry"]),
        ("warm or cool", ENERGY, ["heater", "cooler", "hot plate", "freezer", "oven", "condenser", "heat exchanger"]),
        ("mix", WATER, ["stirred tank", "kneader", "shaker", "spray nozzle", "static mixer", "dissolver", "blender"]),
        ("part", MUD, ["sieve", "filter", "press", "centrifuge", "calm basin", "evaporator", "dryer", "distillation", "magnet",
                       "cyclone", "membrane", "crystal pan"]),
        ("change", ROUND, ["furnace", "kiln", "fermenter", "converter", "electrolyser", "reactor"]))
assert sum(len(names) for _, _, names in TREE) == len({n for _, _, names in TREE for n in names}) == 40


@figure("t1-01-family-tree-of-units", size=(FULL, H), kind="drawing",
        alt="A tree with five branches. Move: pump, belt, fan, compressor, screw, crane, pipe, lorry. Warm or cool: heater, cooler, hot plate, freezer, oven, condenser, heat exchanger. Mix: stirred tank, kneader, shaker, spray nozzle, static mixer, dissolver, blender. Part: sieve, filter, press, centrifuge, calm basin, evaporator, dryer, distillation, magnet, cyclone, membrane, crystal pan. Change: furnace, kiln, fermenter, converter, electrolyser, reactor.")
def way(c):
    page(c, FULL, H)
    top = box(c, 6.73, 8.65, 5.4, 0.62, "What does the box do?", strong=True)
    c.segment((6.73, top[1] - 0.31), (6.73, 7.85))
    c.segment((1.4, 7.85), (12.1, 7.85))
    for k, (name, colour, names) in enumerate(TREE):
        x = 1.4 + 2.675 * k
        c.arrow((x, 7.85), (x, 7.4))
        box(c, x, 7.08, 2.35, 0.62, name, colour=colour, strong=True)
        c.segment((x - 1.05, 6.77), (x - 1.05, 6.35 - 0.52 * (len(names) - 1)), color=colour, width=1.2)
        for i, n in enumerate(names):
            y = 6.35 - 0.52 * i
            c.segment((x - 1.05, y), (x - 0.88, y), color=colour, width=1.2)
            words(c, x - 0.85, y, n, pos="right")
