"""M3, Chapter 4, section 6. The stress through a tempered pane, alone and under a bend. A model."""

# names
import math

from _m3 import CERAMIC, CRACK, GREY, PULL, arrow, curve, mark, page, plot, says, words

from chb.figlib import BACK, FULL, figure, tint
# end

H = 3.4
T, FACE, BEND = 6.0, 100.0, 80.0


@figure("m3-04-glass-under-pressure", size=(FULL, H), aspect="auto", kind="graph",
        alt="Stress in megapascals against the place in a pane of six millimetres, a model. The curve of the tempered pane is a parabola: minus 100 at both faces, plus 50 in the middle, zero at 1.3 millimetres below each face. A dashed line shows a bend that presses the left face with 80 and pulls the right face with 80. The sum at the right face is minus 20: still a pressure.")
def tempered(c):
    page(c, FULL, H)
    at = plot(c, (1.9, 1.45, 12.6, 7.3), (0, T), (-200, 100), (0, 1, 2, 3, 4, 5, 6), (-200, -100, 0, 100), "place in the pane in mm, from one face to the other", "stress in MPa", drop=0.8)

    def own(z):
        return FACE / 2 - 1.5 * FACE * (2 * z / T - 1) ** 2

    def bend(z):
        return BEND * (2 * z / T - 1)

    zero = T / 2 * (1 - 1 / math.sqrt(3))
    c.path([at(0, 0), at(T, 0), at(T, 100), at(0, 100)], closed=True, color=None, width=0, fill=tint(CRACK, 0.93), layer=BACK)
    c.path([at(0, -200), at(T, -200), at(T, 0), at(0, 0)], closed=True, color=None, width=0, fill=tint(PULL, 0.93), layer=BACK)
    c.segment(at(0, 0), at(T, 0), color=GREY, width=1.0)
    curve(c, at, own, 0, T, colour=CERAMIC, width=2.4)
    curve(c, at, bend, 0, T, colour=GREY, width=1.2, dash="dashed")
    curve(c, at, lambda z: own(z) + bend(z), 0, T, colour=PULL, width=2.0)
    for z, v, colour in ((0, own(0), CERAMIC), (T, own(T), CERAMIC), (T, own(T) + BEND, PULL)):
        mark(c, *at(z, v), colour=colour, r=0.1)
    words(c, *at(1.75, 66), r"\textbf{the pane as it is}", colour=CERAMIC)
    words(c, *at(5.5, 90), "a bend", colour="mutedtext")
    words(c, *at(1.45, -125), [r"\textbf{the bent pane}"], pos="right", colour=PULL)
    words(c, *at(5.05, -150), ["this face still", "feels a pressure"], colour=PULL, line=0.42)
    arrow(c, *at(5.45, -125), *at(5.93, -30), width=1.2)
    words(c, *at(0.12, 85), "pull", pos="right", colour=CRACK)
    words(c, *at(0.12, -185), "pressure", pos="right", colour=PULL)
    c.segment(at(zero, 0), at(zero, -200), color=CERAMIC, width=0.9, dash="dotted")
    says(c, 13.35, 0.22, "model, a parabola with its mean at zero")
