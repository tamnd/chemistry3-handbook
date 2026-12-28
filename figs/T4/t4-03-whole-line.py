"""T4, Chapter 3, Section 5. The whole line from the gas pipe to hydrogen, step by step."""

from _t4_03 import ENERGY, FULL, GONE, MASS, REFORM, SHIFT, arrow, figure, page, says, stream, unit, words

H = 2.7


@figure("t4-03-whole-line", size=(FULL, H), kind="drawing",
        alt="Six boxes in two rows. Upper row: take sulfur out, reforming in tubes with fire, shift in two beds. Lower row, from right to left: wash carbon dioxide out, turn the last traces of carbon monoxide back into methane, hydrogen. Smoke with carbon dioxide leaves the fire, and a second stream of carbon dioxide leaves the washing.")
def way(c):
    page(c, FULL, H)
    up, low = 4.6, 1.9
    a = unit(c, 3.0, up, ["sulfur", "out"], w=2.0, h=1.2)
    b = unit(c, 6.6, up, ["reforming", "in the fire"], w=2.2, h=1.2, colour=REFORM, strong=True)
    d = unit(c, 10.6, up, ["shift in", "two beds"], w=2.2, h=1.2, colour=SHIFT, strong=True)
    e = unit(c, 10.6, low, ["carbon dioxide", "out"], w=2.6, h=1.2)
    f = unit(c, 6.6, low, ["last traces", "to methane"], w=2.3, h=1.2)
    stream(c, (0.3, up), a)
    stream(c, a, b)
    stream(c, b, d)
    stream(c, d, e)
    stream(c, e, f)
    stream(c, f, (2.6, low))
    words(c, 1.1, up + 0.4, "gas", colour=MASS)
    words(c, 2.5, low, "hydrogen", pos="left", colour=MASS)
    arrow(c, [(6.6, up + 0.6), (6.6, up + 1.35)], "gone")
    words(c, 6.85, up + 1.15, "smoke with CO₂", pos="right", colour=GONE)
    arrow(c, [(10.6, low - 0.6), (10.6, low - 1.35)], "gone")
    words(c, 10.85, low - 1.05, "CO₂, nearly pure", pos="right", colour=GONE)
    arrow(c, [(4.35, up - 1.35), (5.7, up - 0.62)], "energy")
    words(c, 4.25, up - 1.4, "fire", pos="left", colour=ENERGY)
    says(c, 5.2, 0.35, "drawn: the order of the steps")
