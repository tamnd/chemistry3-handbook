import math

from _p8 import EDGE, GLASS, GREY, METAL, STRUT, WATER, page, smooth, tint

from chb.figlib import BACK, FILL, FULL, figure

COLOURS = "real"


def glasses(c, x, y):
    """Safety glasses from the front."""
    for k in (-1, 1):
        c.rounded_rect(x + k * 0.52 - 0.42, y - 0.26, x + k * 0.52 + 0.42, y + 0.26, 0.12, color=METAL, width=1.6, fill=tint(WATER, 0.88))
        c.path(smooth([(x + k * 0.94, y + 0.1), (x + k * 1.12, y + 0.14), (x + k * 1.18, y - 0.05)]), color=METAL, width=1.6)
    c.segment((x - 0.1, y + 0.08), (x + 0.1, y + 0.08), color=METAL, width=1.8)


@figure("p8-02-lab-film-on-a-wire", size=(FULL, 3.3), kind="apparatus",
        alt="A tray on a table with a clear plastic cup, marked lab, do not drink. Beside it three frames of wire on their handles: A "
            "is flat, B is bent like a saddle, C is folded with one half up. Behind them a sheet of paper with a straight line. Two pairs of "
            "safety glasses, one for each person.")
def lab(c):
    page(c, FULL, 3.3)
    t = 0.95
    c.path([(0.3, t + 0.45), (0.45, t), (12.95, t), (13.1, t + 0.45)], color=METAL, width=2.4)
    c.text((6.7, 0.45), STRUT + "tray")
    # the cup
    x, h = 2.0, 2.3
    side = lambda u: 1.0 + 0.32 * u  # noqa: E731
    c.path([(x - side(0), t + 0.08), (x + side(0), t + 0.08), (x + side(0.65), t + 0.08 + 0.65 * h), (x - side(0.65), t + 0.08 + 0.65 * h)], closed=True, color=None,
           fill=tint(WATER, 0.75), layer=BACK)
    c.segment((x - side(0.65), t + 0.08 + 0.65 * h), (x + side(0.65), t + 0.08 + 0.65 * h), color=EDGE, width=0.9)
    c.path([(x - side(1), t + 0.08 + h), (x - side(0), t + 0.08), (x + side(0), t + 0.08), (x + side(1), t + 0.08 + h)], color=GLASS, width=2.0)
    c.rounded_rect(x - 0.8, 1.35, x + 0.8, 2.2, 0.03, color="ink", width=0.6, fill="white")
    c.text((x, 1.96), STRUT + "lab, do", size="small")
    c.text((x, 1.58), STRUT + "not drink", size="small")
    c.text((x, 4.25), STRUT + "100 mL of water,", size="small")
    c.text((x, 3.85), STRUT + "5 mL of washing-up liquid", size="small")
    # paper with a line
    c.rounded_rect(4.6, 2.2, 12.9, 5.6, 0.03, color=GREY, width=0.8, fill="white", layer=BACK)
    c.segment((4.6, 4.2), (12.9, 4.2), color=GREY, width=0.8, layer=BACK)
    c.text((12.8, 5.35), STRUT + "paper with a line", pos="left", gap=0, color=GREY)
    s = 0.1  # 1 mm
    for x, name, lift, words in ((5.95, "A", lambda u: 0.0, "flat"), (8.75, "B", lambda u: 5 * (2 * u * u - 1), "saddle"), (11.55, "C", lambda u: 5 * max(0.0, u), "folded")):
        run = [(x + 0.9 * u, 4.2 + 2.2 * s * lift(u) * 0.6 + 0.13 * math.sqrt(max(0, 1 - u * u))) for u in [-1 + k / 30 for k in range(61)]]
        back = [(p, q - 0.26 * math.sqrt(max(0, 1 - ((p - x) / 0.9) ** 2))) for p, q in reversed(run)]
        c.path([*run, *back], closed=True, color=METAL, width=2.4, fill=tint(WATER, 0.75), layer=FILL)
        foot = back[30]
        c.segment(foot, (x, 1.75), color=METAL, width=2.4, layer=FILL)
        c.circle((x, 1.64), 0.11, color=METAL, width=2.0)
        c.text((x - 0.2, 2.6), STRUT + f"{name}, {words}", pos="left", gap=0)
    # glasses
    glasses(c, 1.55, 7.3)
    glasses(c, 4.45, 7.3)
    c.text((6.1, 7.3), STRUT + "one pair for each person, on before the first bend", pos="right", gap=0)
    c.text((6.1, 6.6), STRUT + "Drawn. Nobody has done it yet.", pos="right", gap=0, color=GREY)
