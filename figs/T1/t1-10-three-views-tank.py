"""T1, Chapter 10, opening. A tank that is washed out, in three views: the tank, a drop of it at two times, and the curve."""

from _t1_10 import FULL, GREY, SALT, WATER, arrow, curve, dot, figure, grains, math, page, panel, plot, stirrer, stream, tank, tap, words

from chb.figlib import particles as pt

H = 2.75


@figure("t1-10-three-views-tank", size=(FULL, H), kind="three-views",
        alt="Three views of a tank with salt water that is washed out. What you see: clean water runs from a tap into a stirred tank, and water leaves at the side. What is in a drop: early there are many ions of sodium and chlorine among the water molecules, later only two. What the curve says: the salt falls fast at first and then more and more slowly.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.85, "What you see")
    tank(c, 1.0, 1.3, 3.3, 4.0, 2.0)
    grains(c, (1.15, 1.45, 3.15, 3.15), 22)
    stirrer(c, 2.4, 1.75, 4.6)
    stream(c, 1.45, 3.3, 4.6)
    tap(c, 1.45, 4.6, 0.3)
    arrow(c, [(3.3, 1.65), (4.2, 1.65)], "gone")
    words(c, 2.0, 5.75, "clean water", colour=WATER)
    words(c, 2.25, 0.65, "salt water runs off")

    panel(c, 4.55, 0.1, 8.95, 6.85, "What is in a drop")
    for k, (name, places) in enumerate((("early", ((0, 1, "Na+"), (1, 3, "Cl-"), (2, 0, "Cl-"), (2, 4, "Na+"), (0, 5, "Cl-"), (1, 0, "Na+"))), ("later", ((1, 1, "Na+"), (2, 4, "Cl-"))))):
        y0 = 3.9 - 2.75 * k
        ions = {(a, b): s for a, b, s in places}
        for i in range(3):
            for j in range(6):
                p = (5.05 + 0.62 * j + 0.3 * (i % 2) - (0.03 if j % 2 else 0), y0 + 0.62 * i)
                if (i, j) in ions:
                    pt.molecule(c, p, ions[i, j], r=0.25)
                else:
                    pt.molecule(c, p, "H2O", r=0.17, turn=(37 * i + 71 * j) % 360)
        words(c, 6.75, y0 + 1.75, name, colour=GREY)
    words(c, 6.75, 0.42, "water, Na⁺ and Cl⁻", colour=SALT)

    panel(c, 9.1, 0.1, 13.35, 6.85, "What the curve says")
    at = plot(c, (9.75, 1.5, 12.7, 5.0), (0, 80), (0, 2.1), (), (), "time", "salt in the tank")
    curve(c, at, lambda t: 2 * math.exp(-t / 20), 0, 80, SALT)
    for t in (5, 55):
        dot(c, at(t, 2 * math.exp(-t / 20)), SALT)
    words(c, at(11, 1.55)[0], at(0, 1.6)[1], "early", pos="right", colour=GREY)
    words(c, at(55, 0)[0], at(0, 0.4)[1], "later", colour=GREY)
