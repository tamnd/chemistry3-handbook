"""T4, Chapter 13: what the thermometer could show in the two bowls"""

from _t4_13 import curve, ENERGY, figure, FULL, page, plot, says, WATER, words

H = 2.8


@figure("t4-13-lab-two-lines", size=(FULL, H), kind="graph",
        alt="Temperature against time, invented numbers. In bowl A the cup falls from 50 to 35 °C and the water of the bowl rises from 20 to 35. After ten minutes the cup goes to bowl B. There it falls from 35 to 27.5, and the water rises from 20 to 27.5.")
def f(c):
    page(c, FULL, H)
    from math import exp
    f = plot(c, (1.2, 1.1, 12.9, 6.6), (0, 20), (15, 55), xticks=(0, 5, 10, 15, 20), yticks=(20, 30, 40, 50), xlabel="minutes", ylabel="°C")
    fall = lambda t, a, b: b + (a - b) * exp(-t / 1.9)
    p, q = 35 + 15 * exp(-10 / 1.9), 20 + 15 * exp(-10 / 1.9) * -1 + 15
    curve(c, f, lambda t: fall(t, 50, 35), 0, 10, colour=ENERGY)
    curve(c, f, lambda t: fall(t, 20, 35), 0, 10, colour=WATER)
    curve(c, f, lambda t: fall(t - 10, 35, 27.5), 10, 20, colour=ENERGY)
    curve(c, f, lambda t: fall(t - 10, 20, 27.5), 10, 20, colour=WATER)
    c.segment(f(10, 15), f(10, 52), color="grey", width=0.8, dash="dotted")
    words(c, *f(5, 52.5), "bowl A")
    words(c, *f(15, 52.5), "bowl B")
    words(c, *f(3, 43), "cup", pos="right", colour=ENERGY)
    words(c, *f(3, 27), "water of the bowl", pos="right", colour=WATER)
    words(c, *f(12.5, 32.6), "cup", pos="right", colour=ENERGY)
    words(c, *f(12.5, 21), "water of the bowl", pos="right", colour=WATER)
    says(c, 13.2, 0.2, "invented, with no loss to the air")
