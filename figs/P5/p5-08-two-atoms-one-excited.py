"""P5, Chapter 8, fig:fcp-two-floors. The two valleys of iodine far out, and the two different ends."""

from _p5_08 import FULL, GREY, JUMP, Frame, W, atom, axes, figure, num, np, page, say, says
from _p5_iodine import ATOM, END, FLOOR, GROUND, valleys

H = 3.35


@figure("p5-08-two-atoms-one-excited", size=(FULL, H), kind="graph",
        alt="Two valleys against the length of the bond up to 600 picometres. The lower one ends at 12,441 per centimetre above the lowest level, at two iodine atoms in the lowest state. The upper one ends at 20,044, at one iodine atom in the lowest state and one with a star. Between the two ends an arrow with 7,603. The arrow of the light goes up at 267 picometres.")
def draw(c):
    page(c, FULL, H)
    r, low, high = valleys()
    f = Frame(c, (235, 600), (-600, 22000), (1.6, 1.2, 9.3, 7.7))
    axes(c, f, (300, 400, 500, 600), (0, 5000, 10000, 15000, 20000), "length of the bond in pm", "energy in cm⁻¹", yn=num)
    for u, colour in ((low - GROUND, "ink"), (high + FLOOR - GROUND, JUMP)):
        keep = u < 21900
        c.path([f(a, b) for a, b in zip(r[keep], u[keep], strict=True)], color=colour, width=1.5)
    y0, y1 = (float(f(0, e)[1]) for e in (END - ATOM, END))
    for y, colour, words, star in ((y0, "ink", num(END - ATOM), False), (y1, JUMP, num(END), True)):
        c.segment((8.2, y), (10.0, y), color=colour, width=1.0, dash="dashed")
        atom(c, 10.45, y, "I")
        atom(c, 11.45, y, "I")
        if star:
            say(c, 11.73, y + 0.22, "$*$", color=colour)
        say(c, 12.0, y, words, color=colour)
    c.arrow((10.95, y0 + 0.4), (10.95, y1 - 0.4), color=GREY, width=1.2, both=True)
    say(c, 11.1, (y0 + y1) / 2, "7,603 cm⁻¹", color=GREY)
    top = float(np.interp(266.9, r, high)) + FLOOR - GROUND
    c.arrow(f(266.9, 0), f(266.9, top), color=JUMP, width=1.5)
    say(c, 10.2, y0 - 0.6, "both atoms in", color="mutedtext")
    say(c, 10.2, y0 - 1.02, "the lowest state", color="mutedtext")
    say(c, 10.2, y1 + 0.55, "one atom excited", color="mutedtext")
    says(c, W - 0.2, 0.45, "computed, heights to scale")
