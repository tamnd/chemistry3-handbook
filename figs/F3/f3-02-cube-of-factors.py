"""F3, Chapter 2, fig:usi-cube-of-factors. A litre as a cube of 10 by 10 by 10 cubic centimetres."""

from _f3_02 import COUNT, GOOD, POINT, tint

from chb.figlib import WIDE, figure

S = 3.6                                                  # the edge of the cube on the page
DX, DY = 1.35, 0.85                                      # the edge that goes to the back


@figure("f3-02-cube-of-factors", size=(WIDE, 2.2), kind="drawing",
        alt="A cube with lines on its three faces that cut each edge into ten parts. The front edge says 10 centimetres, the top face "
            "100 square centimetres, the whole cube 1000 cubic centimetres. One small cube at a corner is coloured: 1 cubic "
            "centimetre.")
def cube_of_factors(c):
    front, top, side = [(0, 0), (S, 0), (S, S), (0, S)], [(0, S), (S, S), (S + DX, S + DY), (DX, S + DY)], [(S, 0), (S + DX, DY), (S + DX, S + DY), (S, S)]
    for face, colour, t in ((front, GOOD, 0.85), (top, GOOD, 0.65), (side, GOOD, 0.75)):
        c.polygon(face, color=colour, width=0.9, fill=tint(colour, t))
    e = S / 10
    c.polygon([(S - e, 0), (S, 0), (S, e), (S - e, e)], width=0.4, color=POINT, fill=POINT)
    c.polygon([(S, 0), (S + DX / 10, DY / 10), (S + DX / 10, DY / 10 + e), (S, e)], width=0.4, color=POINT, fill=POINT)
    for k in range(1, 10):
        t = k / 10
        for a, b in (((S * t, 0), (S * t, S)), ((0, S * t), (S, S * t)), ((S * t, S), (S * t + DX, S + DY)), ((DX * t, S + DY * t), (S + DX * t, S + DY * t)),
                     ((S + DX * t, DY * t), (S + DX * t, S + DY * t)), ((S, S * t), (S + DX, S * t + DY))):
            c.segment(a, b, color=GOOD, width=0.35)
    c.text((S / 2, -0.35), "edge: 10 cm", pos="center")
    c.text((S + DX + 0.35, S + DY - 0.3), r"top face: $10\times10 = 100\ \mathrm{cm^2}$", pos="right", gap=0)
    c.text((S + DX + 0.35, S / 2 + 0.6), r"cube: $10\times10\times10 = 1000\ \mathrm{cm^3}$", pos="right", gap=0, color=COUNT)
    c.text((S + DX + 0.35, 0.3), r"one small cube: $1\ \mathrm{cm^3}$", pos="right", gap=0, color=POINT)
    c.segment((S + DX / 10 + 0.05, 0.25), (S + DX + 0.25, 0.3), color=POINT, width=0.7)
