"""T4, Chapter 4, Section 5. The loop: compressor, converter, cooler, separator, back again, and the purge."""

from _t4_04 import ENERGY, FAST, FAR, FULL, GONE, MASS, ROUND, arrow, figure, page, says, stream, unit, words

H = 2.9


@figure("t4-04-synthesis-loop", size=(FULL, H), kind="drawing",
        alt="A flow sheet of the loop. Fresh gas goes through a compressor and joins the gas that comes back. Both enter the converter, where 15 percent of the gas reacts. After the converter come the cooler, which takes heat out, and the separator, from which liquid ammonia leaves below. The rest of the gas goes back above, through a fan, and a small purge leaves.")
def way(c):
    page(c, FULL, H)
    y, up = 2.7, 5.7
    a = unit(c, 2.3, y, "compressor", w=2.1)
    b = unit(c, 5.9, y, ["converter"], w=1.9, h=1.7, colour=FAST, strong=True)
    d = unit(c, 8.8, y, "cooler", w=1.6)
    e = unit(c, 11.7, y, "separator", w=1.9, h=1.4, colour=FAR, strong=True)
    f = unit(c, 7.9, up, "fan", w=1.2, h=0.8)
    stream(c, (0.2, y), a)
    stream(c, a, b)
    stream(c, b, d)
    stream(c, d, e)
    stream(c, e, (11.7, 0.7))
    stream(c, e, f, "round", by=[(11.7, up)])
    stream(c, f, (4.1, y + 0.05), "round", by=[(4.1, up)])
    arrow(c, [(9.9, up), (9.9, up + 1.1)], "gone")
    arrow(c, [(8.8, y - 0.55), (8.8, y - 1.6)], "energy")
    words(c, 0.7, y + 0.55, ["fresh", "gas"], colour=MASS)
    words(c, 10.1, up + 0.8, "purge", pos="right", colour=GONE)
    words(c, 8.6, 0.8, "heat", pos="center", colour=ENERGY)
    words(c, 11.45, 0.95, "liquid ammonia", pos="left", colour=MASS)
    words(c, 5.9, up - 0.35, "what did not react", colour=ROUND)
    words(c, 5.9, 1.3, ["15 percent of", "the gas reacts"], colour=FAST)
    says(c, 13.3, 0.25, "drawn: the order of the steps")
