"""P8, Chapter 9: the three pieces of paper of the cone lab and what each becomes, all on one scale."""

from _p8_09 import BACK, EDGE, FULL, GREY, OILEDGE, figure, math, page, panel, polar, rect, says, tint, turn, words

S = 0.155                                    # centimetres of the page for each centimetre of paper
PAPER = tint(OILEDGE, 0.86)
assert abs(2 * math.asin(2 / 12) * 180 / math.pi - 19.2) < 0.05
assert abs(60 / 360 * 2 * 12 - 4) < 1e-9 and abs(30 / 360 * 2 * 24 - 4) < 1e-9 and abs(9.4 / math.pi - 3) < 0.01


def sector(c, tip, inner, outer, whole):
    """A piece of a ring round tip, with its strip for the tape on the right side."""
    a0, a1 = 90 - whole / 2, 90 + whole / 2
    n = 40
    far = [polar(tip, a0 + whole * k / n, S * outer) for k in range(n + 1)]
    near = [polar(tip, a1 - whole * k / n, S * inner) for k in range(n + 1)] if inner else [tip]
    c.path([*far, *near], closed=True, color="ink", width=1.3, fill=PAPER)
    c.path([turn(tip, a0, S * inner + 0.03, 0), turn(tip, a0, S * outer, 0), turn(tip, a0, S * outer - 0.06, -S), turn(tip, a0, S * inner + 0.12, -S)], closed=True,
           color=GREY, width=0.8, fill=tint(GREY, 0.62))


def cone_of_paper(c, x, y, small, wide, high=12):
    """The rolled piece from the side, with the wide mouth up."""
    a, b, h = S * small / 2, S * wide / 2, S * high
    oval = [(x + b * math.cos(t * math.pi / 20), y + h + 0.28 * b * math.sin(t * math.pi / 20)) for t in range(41)]
    foot = [(x + a * math.cos(math.pi + t * math.pi / 20), y + 0.28 * a * math.sin(math.pi + t * math.pi / 20)) for t in range(21)]
    c.path([(x - b, y + h), *foot, (x + b, y + h)], closed=False, color="ink", width=1.3, fill=PAPER)
    c.path(oval, closed=True, color="ink", width=1.1, fill=tint(GREY, 0.45))


@figure("p8-09-lab-cones", size=(FULL, 3.6), kind="apparatus",
        alt="Three flat pieces of paper and what they become. First a piece of a circle with sides of 12 centimetres and an angle of 60 degrees: a "
            "pointed cone, 4 centimetres wide. Then a piece of a ring from 12 to 24 centimetres with an angle of 30 degrees: an open cone, 2 and 4 "
            "centimetres wide. Then a rectangle of 9.4 by 12 centimetres: a tube, 3 centimetres wide. Each has a grey strip of one centimetre for tape.")
def cones(c):
    page(c, FULL, 3.6)
    for k, t in enumerate(("pointed cone", "open cone", "tube")):
        x0 = 0.15 + 4.45 * k
        panel(c, x0, 0.65, x0 + 4.25, 9.05, t)
        c.path([(x0 + 2.1, 4.35), (x0 + 2.1, 3.85)], arrow="->", width=1.3)
        words(c, x0 + 2.35, 4.1, "roll", pos="right", colour="mutedtext")
    y = 4.65
    # the pointed cone
    tip = (2.2, y)
    sector(c, tip, 0, 12, 60)
    words(c, tip[0], y + 0.85, "60°")
    words(c, 1.45, y + 0.95, "12", pos="left", colour=EDGE)
    # the open cone
    tip = (6.65, y)
    for s in (-1, 1):
        c.segment(tip, polar(tip, 90 + 15 * s, S * 12), color=GREY, width=0.9, dash="dashed")
    sector(c, tip, 12, 24, 30)
    words(c, tip[0], y + 1.15, "30°")
    words(c, tip[0] - 0.5, y + 0.95, "12", pos="left", colour=EDGE)
    words(c, tip[0] - 0.85, y + 2.75, "12", pos="left", colour=EDGE)
    # the tube
    x, w, h = 10.45, S * 9.4, S * 12
    rect(c, x, y + 0.7, x + w, y + 0.7 + h, "ink", 1.3, PAPER)
    rect(c, x + w, y + 0.7, x + w + S, y + 0.7 + h, GREY, 0.8, tint(GREY, 0.62), BACK)
    words(c, x + w / 2, y + 0.42, "9.4", colour=EDGE)
    words(c, x - 0.1, y + 0.7 + h / 2, "12", pos="left", colour=EDGE)
    c.segment((x + w + S / 2, y + 0.7 + h + 0.05), (x + w + 0.35, y + 3.15), color="muted", width=0.6)
    words(c, x + w + 0.3, y + 3.35, "1, for tape", colour="mutedtext")
    y = 1.3
    cone_of_paper(c, 2.2, y, 0.02, 4)
    cone_of_paper(c, 6.65, y, 2, 4)
    cone_of_paper(c, 11.2, y, 3, 3)
    for x, t in ((2.2, "4"), (6.65, "4"), (11.2, "3")):
        words(c, x + 0.45, y + S * 12, t, pos="right", colour=EDGE)
    words(c, 6.65 + 0.3, y + 0.05, "2", pos="right", colour=EDGE)
    for x in (2.2, 6.65, 11.2):
        words(c, x - 0.45, y + 1.0, "12", pos="left", colour=EDGE)
    words(c, 0.15, 0.25, "all lengths in cm", pos="right", colour="mutedtext")
    says(c, 13.3, 0.25, "drawn, nobody has done it yet")
