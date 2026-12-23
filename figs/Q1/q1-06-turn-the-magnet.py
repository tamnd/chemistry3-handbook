"""Q1, Chapter 6, fig:spi-turn-the-magnet, the still picture of interactive/turn-the-magnet: the magnet is turned by 60 degrees."""

from _q1_06 import BACK, FULL, GREY, INK, KINETIC, SQUARE, bar, math, page, share, text, tint

from chb.figlib import figure

H = 2.4
TURN = 60
assert round(share(TURN), 10) == 0.75


@figure("q1-06-turn-the-magnet", size=(FULL, H), kind="graph",
        alt="Left a circle in the room with an upright arrow z and the direction of the magnet, 60 degrees away. In the middle a circle on paper with the right angle between up and down, "
            "and the state at 30 degrees. Right two bars: up 0.75, down 0.25.")
def turn(c):
    page(c, FULL, H)
    y, r = 3.0, 1.75
    x = 2.4
    c.circle((x, y), r, n=100, color=tint(GREY, 0.4), width=0.8)
    c.arrow((x, y), (x, y + r), color=GREY, width=1.3)
    text(c, x, y + r, "$z$", INK, "above", gap=2)
    a = math.radians(TURN)
    c.arrow((x, y), (x + r * math.sin(a), y + r * math.cos(a)), color=KINETIC, width=2.2)
    c.arc((x, y), 0.75, 90 - TURN, 90, color=KINETIC, width=1.0)
    text(c, x + 1.05 * math.sin(a / 2), y + 1.05 * math.cos(a / 2), "60°", INK)
    text(c, x, 0.55, "the magnet in the room", INK, size="small")
    x = 6.1
    c.path([(x + 0.0 + 2 * r * 0.95 * math.cos(t * math.pi / 180), 1.75 + 2 * r * 0.95 * math.sin(t * math.pi / 180)) for t in range(0, 91, 2)], color=tint(GREY, 0.4), width=0.8, layer=BACK)
    big, o = 2 * r * 0.95, (x, 1.75)
    c.arrow(o, (x + big, 1.75), color=GREY, width=1.3)
    c.arrow(o, (x, 1.75 + big), color=GREY, width=1.3)
    text(c, x + big, 1.75, "up", INK, "below", gap=3)
    text(c, x, 1.75 + big, "down", INK, "above", gap=2)
    b = a / 2
    tip = (x + big * math.cos(b), 1.75 + big * math.sin(b))
    c.arrow(o, tip, color=SQUARE, width=2.2)
    c.arc(o, 1.0, 0, TURN / 2, color=SQUARE, width=1.0)
    text(c, x + 1.45 * math.cos(b / 2), 1.75 + 1.45 * math.sin(b / 2), "30°", INK)
    c.segment(tip, (tip[0], 1.75), color=INK, width=0.6, dash="dotted")
    c.segment(tip, (x, tip[1]), color=INK, width=0.6, dash="dotted")
    text(c, x + 0.5 * big, 0.55, "the state on paper", INK, size="small")
    x0, y0, k = 11.1, 1.75, 3.3
    c.segment((x0 - 0.55, y0), (x0 + 1.9, y0), color=INK, width=0.8)
    for i, (w, v) in enumerate((("up", share(TURN)), ("down", 1 - share(TURN)))):
        bar(c, x0 + 1.3 * i, y0, 0.8, k * v, SQUARE, 0.5)
        text(c, x0 + 1.3 * i, y0 + k * v, f"{v:.2f}", INK, "above", gap=2)
        text(c, x0 + 1.3 * i, y0, w, INK, "below", gap=3)
    text(c, x0 + 0.65, 0.55, "the chances", INK, size="small")
