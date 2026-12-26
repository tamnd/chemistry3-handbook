"""T1, Chapter 9, Section 4. The temperature of a flame of methane that loses no heat, against the excess of air."""

from _t1_09 import BACK, ENERGY, FULL, GREY, curve, dot, figure, flame_at, page, plot, rect, tint, words

H = 2.8


@figure("t1-09-flame-against-air", size=(FULL, H), kind="graph",
        alt="A graph of the temperature of the flame in degrees Celsius against the excess air from 0 to 200 percent. The curve begins at 2053 degrees with exactly enough air and falls: 1796 at 20 percent, 1515 at 50 and 1207 at 100 percent. The space on the left of zero is grey: too little air, another sum.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 12.7, 5.9), (-40, 200), (0, 2400), (0, 20, 50, 100, 150, 200), (0, 500, 1000, 1500, 2000), "excess air, percent", "flame that loses no heat, °C", grid=True)
    a, b = at(-40, 0), at(0, 2400)
    rect(c, a[0], a[1], b[0], b[1], colour=None, fill=tint(GREY, 0.85), layer=BACK)
    words(c, (a[0] + b[0]) / 2, 3.4, ["too little", "air: not", "drawn"], colour=GREY)
    curve(c, at, lambda x: flame_at(x / 100), 0, 200, ENERGY, 2.0, n=50)
    for x, name in ((0, "2053, exactly enough"), (20, "1796"), (50, "1515"), (100, "1207, twice the air")):
        p = at(x, flame_at(x / 100))
        dot(c, p, ENERGY)
        words(c, p[0] + 0.12, p[1] + 0.27, name, pos="right")
