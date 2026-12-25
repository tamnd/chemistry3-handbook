"""P5, Chapter 3, fig:rgd-hill-of-co. The crowd of carbon monoxide at five temperatures. The still picture of the moving figure."""

from _p5_03 import CO_B, CO_D, FULL, GREY, JUMP, MARK, SHAKE, TURN, Frame, crowd, figure, page, say, says

H = 2.9
ROWS = ((10, "#1D4ED8", "solid", (2.0, 38)), (20, JUMP, "dashed", (3.2, 25)), (100, TURN, "solid", (6.3, 14.2)), (298, SHAKE, "dashed", (11.2, 9.6)), (1000, GREY, "solid", (20, 6.0)))


@figure("p5-03-hill-of-co", size=(FULL, H), kind="graph",
        alt="The share of the molecules in each level J from 0 to 30 for five temperatures. At 10 kelvin the hill is narrow with its top of 43 percent at J = 1. At 20, 100, 298 and 1000 kelvin it gets lower and wider, and its top moves to J = 1, 4, 7 and 13.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 30), (0, 46), (1.05, 1.05, 12.7, 6.55))
    f.axes("J", "", xticks=range(0, 31, 5), yticks=(0, 10, 20, 30, 40), over=(0.3, 0.2))
    say(c, 0.1, 7.0, r"share of the molecules, \%", color="mutedtext")
    for T, colour, dash, at in ROWS:
        p = [100 * s for s in crowd(CO_B, float(T), CO_D)][:31]
        p += [0.0] * (31 - len(p))
        f.curve((list(range(31)), p), color=colour, width=1.3, dash=dash)
        for j, s in enumerate(p):
            c.circle(f(j, s), 0.05, color=colour, width=0.3, fill=colour, layer=MARK)
        say(c, *f(*at), f"{T} K", color=colour, size="normalsize")
    says(c, 12.9, 5.9, "calculated from B and T")
