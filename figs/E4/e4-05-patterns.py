"""E4, Chapter 5, Section 5.4: the fourteen radii, the saw and the line, three patterns, garnet, and the check on three slopes."""

# names
from _e4_ppm import (BASALT, DARK, FULL, GARNET, GREY, MELT, NUMBER, ONE, RADIUS, RARE, SEVEN, THREE, TWO, W, batch, column, dot, figure, kept, mark, over, page, pattern, plot, says,
                     trail, with_garnet, words)
# end

ALL = tuple(RARE)
MINE = over("558-29-1")
assert len(ALL) == 14 and len(MINE) == 8


@figure("e4-05-fourteen-shrinking-ions", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The radius of fourteen ions against the number of the element from 57 to 71. It falls evenly from 116 picometres for lanthanum to 97.7 for lutetium. There is a gap at number 61.")
def shrink(c):
    page(c, FULL, 2.5)
    at = plot(c, (1.4, 1.25, 11.6, 5.3), (56, 72), (95, 120), (60, 65, 70), (95, 100, 105, 110, 115, 120), "number of the element", "radius in pm", grid=True)
    assert abs(1 - RADIUS["Lu"] / RADIUS["La"] - 0.16) < 0.005
    for s in ALL:
        x, y = at(NUMBER[s], RADIUS[s])
        dot(c, x, y, ONE)
        words(c, x + 0.08, y + 0.36, s)
    words(c, at(61, 0)[0], at(61, 98)[1], ["no lasting", "isotope"], colour="mutedtext", line=0.42)
    c.segment((at(61, 0)[0], at(61, 101)[1]), (at(61, 0)[0], at(61, 108)[1]), color=GREY, width=0.8, dash="dashed")
    says(c, W - 0.2, 0.5, "measured in crystals")


@figure("e4-05-sawtooth-and-line", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Left: the contents of eight rare earths of basalt 558-29-1 in ppm on a scale of powers of ten, a jagged line. Right: the same contents divided by the chondrite, a smooth line that falls gently from near 40 to 15.")
def saw(c):
    page(c, FULL, 2.7)
    ppm = {s: BASALT["558-29-1"][s] for s in MINE}
    a = pattern(c, (1.2, 1.2, 6.2, 5.9), (0.1, 100), (0.1, 1, 10, 100), elements=(), ylabel="ppm")
    trail(c, a, ppm, GREY, sign=dot, width=1.6)
    b = pattern(c, (7.9, 1.2, 12.9, 5.9), (1, 100), (1, 10, 100), elements=())
    trail(c, b, MINE, ONE, sign=dot, width=2.0)
    for at in (a, b):
        for k, s in enumerate(MINE):
            x = at(s, 1)[0]
            low = k % 2
            c.segment((x, 1.2), (x, 1.12 - 0.42 * low), color="light" if low else "ink", width=0.7)
            words(c, x, 0.9 - 0.42 * low, s)
    says(c, W - 0.2, 6.55, "measured")


@figure("e4-05-three-patterns", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three rare-earth patterns. The crust falls from 121 at lanthanum to 20 at lutetium, with low points at europium and dysprosium. Basalt 558-29-1 falls gently from about 40 to 16. Basalt 556-2-1 rises from about 7 to 18.")
def three(c):
    page(c, FULL, 2.9)
    at = pattern(c, (1.2, 1.2, 12.6, 6.4), (2, 200), (2, 5, 10, 20, 50, 100, 200), elements=ALL)
    crust, up = column("crust_ppm"), over("556-2-1")
    assert abs(crust["Ce"] / crust["Yb"] - 5.4) < 0.05 and abs(MINE["Ce"] / MINE["Yb"] - 2.5) < 0.05 and abs(up["Ce"] / up["Yb"] - 0.61) < 0.006
    for v, colour in ((crust, DARK), (MINE, ONE), (up, THREE)):
        trail(c, at, v, colour, sign=dot, width=1.9)
    words(c, at("Pr", 110)[0], at("Pr", 125)[1], "the crust", pos="right", colour=DARK)
    words(c, at("Pr", 1)[0], at("Pr", 23)[1], "558-29-1", colour=ONE)
    words(c, at("Pr", 1)[0] + 0.3, at("Pr", 7.6)[1], "556-2-1", colour=THREE)
    says(c, W - 0.2, 0.3, "measured")


@figure("e4-05-garnet-holds-the-small-ones", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The melt at 7 percent as a pattern of seven rare earths. Without garnet it falls gently from 30 to 13. With 4 percent of garnet it starts at the same 30 and falls to 4.4 for ytterbium and 4.3 for lutetium.")
def garnet(c):
    page(c, FULL, 2.8)
    at = pattern(c, (1.2, 1.3, 9.4, 6.1), (1, 100), (1, 2, 5, 10, 20, 50, 100))
    plain = {e: batch(0.07, e) for e in SEVEN}
    red = {e: batch(0.07, e, with_garnet(0.04)) for e in SEVEN}
    assert abs(red["Yb"] - 4.4) < 0.05 and abs(red["Ce"] - 30.0) < 0.05
    trail(c, at, plain, MELT, sign=mark, width=2.2)
    trail(c, at, red, GARNET, sign=mark, width=2.2)
    words(c, 9.6, at("Lu", plain["Lu"])[1], "no garnet", pos="right", colour=MELT)
    words(c, 9.6, at("Lu", red["Lu"])[1], [r"4\,\% garnet", "stays behind"], pos="right", colour=GARNET)
    says(c, W - 0.2, 0.35, r"model, 7\,\% melted")


@figure("e4-05-check-slope-of-a-pattern", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three patterns of seven rare earths with the letters A, B and C. A rises from left to right. B falls and has a steep right end. C falls gently.")
def slope(c):
    page(c, FULL, 2.6)
    at = pattern(c, (1.2, 1.2, 11.6, 5.7), (0.5, 100), (1, 10, 100))
    a = {e: kept(0.08, e) for e in SEVEN}
    b = {e: batch(0.08, e, with_garnet(0.05)) for e in SEVEN}
    small = {e: batch(0.02, e) for e in SEVEN}
    assert a["Ce"] < a["Lu"] and b["Gd"] / b["Yb"] > 3 and small["Gd"] / small["Yb"] < 3
    for v, colour, name, dy in ((a, ONE, "A", 0.36), (b, TWO, "B", -0.38), (small, THREE, "C", 0.36)):
        trail(c, at, v, colour, sign=mark, width=2.0)
        x, y = at("Nd", v["Nd"])
        words(c, x + 0.5, y + dy, f"${name}$", colour=colour)
    says(c, W - 0.2, 0.3, "invented")
