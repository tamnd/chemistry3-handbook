"""P6, Chapter 10, fig:vir-keep-out. An atom with the room that it closes to the centre of the next one."""

from _p6_10 import BACK, ENERGY, FULL, GREY, MARK, WAY, ball, cos, page, pi, sin, tint, words

from chb.figlib import figure


@figure("p6-10-ball-that-keeps-out", size=(FULL, 2.7), kind="drawing",
        alt="A small blue ball with the radius one half d lies in the middle of a large pale ball with the radius d. A second "
            "small ball touches the first one, and its centre lies just on the surface of the large ball. An arrow of the "
            "length d joins the two centres.")
def fig(c):
    page(c, FULL, 2.7)
    x, y, d = 5.0, 3.4, 2.5
    c.circle((x, y), d, color=GREY, width=1.1, fill=tint(GREY, 0.86), layer=BACK)
    c.path([(x + d * cos(t * pi / 90), y + 0.3 * d * sin(t * pi / 90)) for t in range(90, 181)], color=GREY, width=0.7)
    c.path([(x + d * cos(t * pi / 90), y + 0.3 * d * sin(t * pi / 90)) for t in range(91)], color=GREY, width=0.7, dash="dotted")
    a = 24 * pi / 180
    p = (x + d * cos(a), y + d * sin(a))
    ball(c, x, y, d / 2)
    ball(c, *p, d / 2, color=ENERGY, light=0.7)
    c.arrow((x, y), p, width=1.4, layer=MARK)
    words(c, x + 0.3 * d * cos(a) - 0.12, y + 0.3 * d * sin(a) + 0.3, "$d$")
    words(c, x, y - 0.85, "atom", color=WAY)
    words(c, x, y - 1.75, "closed room", color=GREY)
    words(c, 9.0, 4.4, "second atom", pos="right", color=ENERGY)
    words(c, 8.4, 2.3, "Its centre cannot come", pos="right")
    words(c, 8.4, 1.8, "into the grey ball.", pos="right")
