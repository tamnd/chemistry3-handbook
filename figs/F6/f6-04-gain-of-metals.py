"""F6, Chapter 4, fig:phg-gain-of-metals. Old gains beside the gains of the formula, in percent of the metal."""

from _f6_04 import FULL, GREY, SOURCE, TODAY, dot, figure, gain, page, say, tint


assert [round(v, 2) for v in (gain("Sn", 1, 2), gain("Pb", 1, 1), gain("Fe", 2, 3))] == [26.95, 7.72, 42.97]


@figure("f6-04-gain-of-metals", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph with the gain in percent from 0 to 45. Tin: Brun 18.4, Boyle in closed glass 0.6 and 1.25, full gain 27.0. "
            "Lead: Boyle 0.7, Cardan 7.7, Cesalpino 8 to 10, full gain 7.7 for the yellow oxide and 10.3 for red lead. Iron: no old "
            "number, full gain 43.0 for the red oxide.")
def gain_of_metals(c):
    page(c, FULL, 3.1)
    at = lambda v: 2.35 + v * 0.235
    for v in range(0, 46, 10):
        c.segment((at(v), 1.35), (at(v), 7.1), color=tint(GREY, 0.7), width=0.6)
        say(c, at(v), 1.0, str(v), color=GREY)
    say(c, at(22.5), 0.5, "gain in percent of the metal", color=GREY)
    for y, name in ((6.0, "tin"), (4.0, "lead"), (2.15, "iron")):
        say(c, 0.2, y, rf"\textbf{{{name}}}", pos="right", size="normalsize")
        c.segment((at(0), y), (at(45), y), color=GREY, width=1.0)
    c.segment((at(0), 1.35), (at(0), 7.1), color=GREY, width=1.2)
    for y, value, words, side in ((6.0, gain("Sn", 1, 2), "white oxide", 1), (4.0, gain("Pb", 1, 1), "yellow", -1), (4.0, gain("Pb", 3, 4), "red lead", 1), (2.15, gain("Fe", 2, 3), "red oxide", 0)):
        c.segment((at(value), y - 0.35), (at(value), y + 0.35), color=TODAY, width=2.4)
        say(c, at(value) + {1: 0.1, -1: 0.25, 0: -0.25}[side], y - (0.62 if side else 0.6), f"{words}, {value:.1f}", pos={1: "right", -1: "left", 0: "center"}[side], color=TODAY)
    for y, value, words, u, v in ((6.0, 100 * 7 / 38, "Brun, 18.4", 0, 0.5), (6.0, 100 * 23 / 3840, "", 0, 0), (6.0, 100 * 12 / 960, "Boyle, closed glass", 1.2, 0.5), (4.0, 100 * 13 / 1920, "Boyle", 0.5, 0.5), (4.0, 100 / 13, "Cardan, 7.7", -0.2, 0.9)):
        dot(c, at(value), y, r=0.1)
        if words:
            say(c, at(value) + u, y + v, words, color=SOURCE)
    c.segment((at(100 / 13), 4.14), (at(100 / 13), 4.68), color=SOURCE, width=0.7)
    c.segment((at(8), 4.0), (at(10), 4.0), color=SOURCE, width=4.0)
    say(c, at(10) + 0.2, 4.4, "Cesalpino, 8 to 10", pos="right", color=SOURCE)
    say(c, at(20), 2.5, "no old number in this chapter", color=GREY)
    dot(c, 10.0, 7.45, r=0.09)
    say(c, 10.2, 7.45, "in old books", pos="right", color=SOURCE)
    c.segment((6.4, 7.28), (6.4, 7.62), color=TODAY, width=2.4)
    say(c, 6.6, 7.45, "all of it changed", pos="right", color=TODAY)
