"""T4, Chapter 4, problem. A loop with four unknown flows."""

from _t4_04 import FULL, GONE, MASS, ROUND, arrow, figure, page, plant, stream, unit, words

H = 2.5
share, flow = plant(0.03, 0.20)
assert [round(100 * v, 1) for v in (share, flow, flow * 0.2, flow * 0.8 * 0.03, flow * 0.8 * 0.97)] == [89.3, 446.4, 89.3, 10.7, 346.4]


@figure("t4-04-problem-loop-with-numbers", size=(FULL, H), kind="drawing",
        alt="A loop. Fresh gas, 100 moles in a second, joins stream d. The sum, a, enters the converter, where 20 percent of the gas reacts. In the separator ammonia leaves as stream b. The gas that did not react goes up. 3 percent of it leaves as the purge c, and the rest is stream d, which goes back.")
def way(c):
    page(c, FULL, H)
    y, up = 1.9, 4.9
    b = unit(c, 6.6, y, ["converter:", "20 percent react"], w=3.3, h=1.4)
    e = unit(c, 11.2, y, "separator", w=2.0, h=1.4)
    stream(c, (0.2, y), (3.1, y))
    stream(c, (3.1, y), b)
    stream(c, b, e)
    stream(c, e, (11.2, 0.2))
    stream(c, e, (3.1, y + 0.05), "round", by=[(11.2, up), (3.1, up)])
    arrow(c, [(9.2, up), (9.2, up + 1.1)], "gone")
    words(c, 1.4, y + 0.55, ["fresh gas", "100 mol/s"], colour=MASS)
    words(c, 4.0, y + 0.35, "a = ?", colour=MASS)
    words(c, 11.4, 0.5, "b = ?", pos="right", colour=MASS)
    words(c, 9.45, up + 0.7, "c = ?, 3 percent", pos="right", colour=GONE)
    words(c, 6.0, up + 0.35, "d = ?", colour=ROUND)
