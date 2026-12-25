"""P5, Chapter 10, fig:wid-summary-map. Four reasons for a width, side by side."""

from _p5_10 import FLY, FULL, GREY, LIFE, MEET, TOOL, W, Graph, figure, gauss, lorentz, page, say, table

H = 3.35


@figure("p5-10-summary-map", size=(FULL, H), kind="map",
        alt="A table with four rows. The life: the wave stops early, the width grows with one over the life, the shape of Lorentz, and it tells how long a state lives. The motion: molecules fly to and fro, it grows with the wavenumber and the root of temperature over mass, the shape of Gauss, and it tells how warm the gas can be. The meetings: the swing loses its step, it grows with the pressure, the shape of Lorentz, and it tells the pressure. The machine: its window is wide, it is the same for each line, the shape of the window, and it tells nothing about the gas.")
def draw(c):
    page(c, FULL, H)
    rows = [["reason", "what happens", "the width grows with", "shape", "it tells you"],
            [r"\textbf{life}", ["the wave", "stops early"], ["one divided", "by the life"], "", ["how long the", "state lives, at least"]],
            [r"\textbf{motion}", ["molecules come", "and go"], ["the wavenumber,", "the root of $T/M$"], "", ["how warm the", "gas is, at most"]],
            [r"\textbf{meetings}", ["the swing loses", "its step"], ["the pressure", ""], "", ["the pressure,", "from afar"]],
            [r"\textbf{machine}", ["its window", "is wide"], ["the window", ""], "", ["nothing about", "the gas"]]]
    ws = (1.75, 2.75, 3.15, 2.0, 3.4)
    mids = table(c, 0.15, H * 2.54 - 0.15, ws, rows, h=[0.8] + [1.7] * 4, inks=None)
    x = 0.15 + sum(ws[:3]) + 0.15
    for y, colour, shape in zip(mids[1:], (LIFE, FLY, MEET, TOOL), (lorentz, gauss, lorentz, None), strict=True):
        g = Graph(c, (x, y - 0.55, x + 1.7, y + 0.6), (-3, 3), (0, 1.02))
        v = [k / 25 for k in range(-75, 76)]
        p = [(a, shape(a, 0, 1.2)) for a in v] if shape else [(-3, 0), (-1.1, 0), (-0.8, 0.95), (0.8, 0.95), (1.1, 0), (3, 0)]
        g.area(p, colour, 0.75)
        g.line(p, colour, 1.5)
