"""E2, Chapter 6: the temperature of the ground against the light that a planet takes in, without a gas and with one layer."""

from _e2_06 import COMPUTED, FULL, GREY, HEAT, Plot, figure, kelvin, np, page, words

H = 3.1


@figure("e2-06-problem-two-planets", size=(FULL, H), kind="graph",
        alt="Two curves against the light from 0 to 400 watts for each square metre. The lower one, no gas, and the upper one, one layer, both rise and get flatter. Dotted upright lines stand at 110 for Mars and at 240 for the earth.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 11.0, 7.1), (0, 400), (100, 350))
    p.axes(range(0, 401, 50), range(100, 351, 50), xlabel="light that the planet takes in, in W/m²", ylabel="temperature of the ground in K")
    x = np.linspace(6, 400, 300)
    p.points(x, kelvin(x), COMPUTED, 1.8)
    p.points(x[kelvin(2 * x) >= 100], kelvin(2 * x)[kelvin(2 * x) >= 100], HEAT, 1.8)
    for v, name in ((110, "Mars"), (240, "earth")):
        p.upright(v, 100, 350, GREY, 0.9, "dotted")
        p.text(v + 5, 112, name, pos="right")
    words(c, 11.15, p.at(0, float(kelvin(400)))[1], "no gas", COMPUTED, pos="right")
    words(c, 11.15, p.at(0, float(kelvin(800)))[1], "one layer", HEAT, pos="right")
