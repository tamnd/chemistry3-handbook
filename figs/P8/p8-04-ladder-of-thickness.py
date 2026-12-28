from _p8_04 import EDGE, FULL, GREY, MAIN, MARK, OIL, OILEDGE, WATER, figure, math, page, tint, words

COLOURS = "real"
THINGS = [(0.28, "a molecule of water", "0.28 nm"), (1.3, "oil on water", "1.3 nm"), (4, "the wall of a cell", "4 nm"),
          (100, "the coat of a lens", "100 nm"), (300, "oil that shows colours", "some 100 nm"), (30e3, "the film of wine", "30 µm"),
          (100e3, "a sheet of paper", "0.1 mm")]


@figure("p8-04-ladder-of-thickness", size=(FULL, 3.1), kind="graph",
        alt="A ladder with seven steps from 0.1 nanometres to 1 millimetre, each ten times the one below. From the bottom: a molecule of "
            "water, 0.28 nanometres; oil on water, 1.3; the wall of a cell, 4; the coat of a lens, 100; oil that shows colours, some "
            "hundred nanometres; the film of wine in a glass, 30 micrometres; a sheet of paper, 0.1 millimetres.")
def ladder(c):
    page(c, FULL, 3.1)
    y = lambda t: 0.5 + 0.98 * (math.log10(t) + 1)           # noqa: E731
    x0, x1 = 2.9, 4.0
    for x in (x0, x1):
        c.segment((x, 0.2), (x, 7.65), color=GREY, width=2.4)
    for k, t in enumerate(["0.1 nm", "1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "0.1 mm", "1 mm"]):
        h = y(10.0 ** (k - 1))
        c.segment((x0, h), (x1, h), color=GREY, width=1.8)
        words(c, x0 - 0.15, h, t, pos="left")
    for t, name, size in THINGS:
        h, me = y(t), t == 1.3
        c.circle((x1, h), 0.1, color=OILEDGE if me else EDGE, width=0.8, fill=OIL if me else tint(WATER, 0.4), layer=MARK)
        c.segment((x1 + 0.12, h), (x1 + 0.75, h), color=OILEDGE if me else EDGE, width=1.0)
        words(c, x1 + 0.85, h, name, pos="right", colour=OILEDGE if me else "ink")
        words(c, 11.4, h, size, pos="right", colour=OILEDGE if me else "ink")
