"""A2, Chapter 10, fig:crs-square. Two signals, two spots on the diagonal and two beside it: a square."""

from _a2_10 import COSY, FULL, GREY, PROTON, STRUT, WRONG, Axis, Signal, comb, figure, page, spots


@figure("a2-10-spectrum-against-itself", size=(FULL, 3.1), aspect="auto", kind="spectrum",
        alt="The spectrum of two signals a and b lies on top of a square and, turned, at its left side. Two rings on the dashed diagonal "
            "stand at a with a and at b with b. Two filled spots stand at the other two corners, a with b and b with a. A red square "
            "joins the four. At the right: on the diagonal it says nothing new; beside it: a and b are partners.")
def square(c):
    page(c, FULL, 3.1)
    x0, x1, y0, y1 = 1.75, 7.45, 0.3, 6.0
    across, down = Axis([(5, 1, x0, x1)]), Axis([(1, 5, y1, y0)])
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.7, fill="white")
    c.segment((x0, y0), (x1, y1), color=GREY, width=0.6, dash="dashed")
    two = [Signal(4.1, 1, ((18, 1),)), Signal(2.0, 1, ((18, 1),))]
    comb(c, across, y1 + 0.07, 0.95, two, "ab", mhz=100)
    comb(c, down, x0 - 0.07, 0.95, two, "ab", mhz=100, turned=True)
    p = [(across.at(u), down.at(v)) for u, v in ((4.1, 4.1), (4.1, 2.0), (2.0, 2.0), (2.0, 4.1))]
    c.polygon(p, color=WRONG, width=1.2)
    spots(c, across, down, ((4.1, 4.1), (2.0, 2.0)), COSY, 0.16, ring=True)
    spots(c, across, down, ((4.1, 2.0), (2.0, 4.1)), COSY, 0.16)
    c.circle((8.35, 4.75), 0.16, n=40, color=COSY, fill="white", width=1.4)
    c.text((8.8, 4.75), STRUT + "on the diagonal:", pos="right", gap=0)
    c.text((8.8, 4.25), STRUT + "a is a, b is b", pos="right", gap=0, color="mutedtext")
    c.circle((8.35, 3.05), 0.16, n=40, color=COSY, fill=COSY)
    c.text((8.8, 3.05), STRUT + "beside the diagonal:", pos="right", gap=0)
    c.text((8.8, 2.55), STRUT + "a and b are partners", pos="right", gap=0, color=PROTON)
    c.text((8.8, 1.35), STRUT + "The two halves say the same.", pos="right", gap=0, color="mutedtext")
