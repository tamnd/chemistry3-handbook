"""T4, Chapter 6, Section 6. The hot line and the cold line of a small plant. The still picture of the moving figure cnt-slide-one-line."""

from _t4_06 import ENERGY, FULL, GREY, LINE, WATER, figure, mark, page, plot, says, tint, words

H = 3.3
HOT = ((0, 70), (4.43, 100), (4.43, 200), (6.14, 420), (6.30, 430), (6.40, 434), (6.49, 440), (7.08, 459), (8.42, 516), (9.96, 615), (12.37, 924))
STEAM = 3.2                                                              # kg/s
COLD = ((0, 30), (0.96, 250), (2.675, 250))                              # MJ/kg from water of 30 °C to steam of 250 °C
SHIFT = 3.75


def hot(q):
    for (a, s), (b, t) in zip(HOT, HOT[1:]):
        if a <= q <= b and b > a:
            return s + (t - s) * (q - a) / (b - a)


def gap(shift):
    """The smallest distance in K and the place of it."""
    best = []
    for k in range(2001):
        z = STEAM * COLD[-1][0] * k / 2000
        q = shift + z
        if q > HOT[-1][0]:
            break
        t = 30 + 220 * min(z / (STEAM * 0.96), 1)
        best.append((hot(q) - t, q, t))
    return min(best)


@figure("t4-06-slide-one-line", size=(FULL, H), kind="graph",
        alt="A graph of temperature against heat in megawatts with two lines. The hot line rises from 70 to 100 degrees Celsius over 4.4 megawatts, jumps to 200 degrees and climbs to 924 degrees at 12.4 megawatts. The cold line starts at 30 degrees, rises to 250 degrees and then runs level while water boils. The two lines come nearest where the acid ends. Left of the start of the cold line the heat goes to cooling water.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.7, 7.2), (0, 13), (0, 1000), range(0, 13, 2), (0, 200, 400, 600, 800, 1000), "heat, MW", "temperature, °C")
    c.path([at(*p) for p in HOT], color=ENERGY, width=2.2)
    c.path([at(SHIFT + STEAM * q, t) for q, t in COLD], color=WATER, width=2.2)
    g, q, t = gap(SHIFT)
    assert 20 <= g < 22
    c.segment(at(q, t), at(q, t + g), color=LINE, width=2.4)
    words(c, at(SHIFT, 0)[0] - 0.12, at(0, 215)[1], [f"nearest: {g:.0f} K"], pos="left", colour=LINE)
    c.segment((at(SHIFT, 0)[0] - 0.12, at(0, 180)[1]), (at(q, 0)[0] - 0.05, at(q, t + g / 2)[1]), color=LINE, width=0.9)
    words(c, at(9.3, 0)[0], at(0, 640)[1], "what must be cooled", pos="left", colour=ENERGY)
    words(c, at(9.3, 0)[0], at(0, 185)[1], "water that becomes steam", colour=WATER)
    a, b = at(0, 0)[0], at(SHIFT, 0)[0]
    y = at(0, 340)[1]
    c.segment((b, at(0, 30)[1]), (b, y + 0.15), color=GREY, width=0.8, dash="dashed")
    c.path([((a + b) / 2, y), (a + 0.05, y)], color=GREY, arrow="->")
    c.path([((a + b) / 2, y), (b - 0.05, y)], color=GREY, arrow="->")
    words(c, (a + b) / 2, y + 0.55, ["to the cooling", "water"], colour=GREY)
    says(c, 13.3, 7.85, "computed")
