"""M1, Chapter 3, fig:avg-check-which. Five measurements for the check, each with a small sketch."""

from _m1_03 import FULL, GREY, INK, LIQUID, SOFT, coil, figure, frame, math, page, rect, say


def osmosis(c, x, y):
    rect(c, x - 0.7, y - 0.6, x + 0.7, y + 0.1, None, LIQUID, 0)
    rect(c, x + 0.25, y + 0.1, x + 0.45, y + 0.6, None, "#A9CFE6", 0)
    c.path([(x - 0.7, y + 0.3), (x - 0.7, y - 0.6), (x + 0.7, y - 0.6), (x + 0.7, y + 0.1), (x + 0.45, y + 0.1), (x + 0.45, y + 0.8)], color=GREY, width=1.1)
    c.path([(x, y + 0.25), (x, y + 0.1), (x + 0.25, y + 0.1), (x + 0.25, y + 0.8)], color=GREY, width=1.1)
    c.segment((x, y - 0.6), (x, y + 0.1), color=INK, width=1.6, dash="dashed")


def light(c, x, y):
    c.segment((x - 0.95, y), (x + 0.95, y), color=INK, width=1.6)
    rect(c, x - 0.4, y - 0.5, x + 0.4, y + 0.5, GREY, LIQUID, 1.0)
    for a in (35, 70, 110, 145, 215, 250, 290, 325):
        a = math.radians(a)
        c.segment((x + 0.15 * math.cos(a), y + 0.15 * math.sin(a)), (x + 0.75 * math.cos(a), y + 0.75 * math.sin(a)), color=GREY, width=0.8)


def ends(c, x, y):
    c.path([(x - 0.8 + 0.05 * k, y + 0.16 * math.sin(0.55 * k)) for k in range(33)], color=GREY, width=1.3)
    for a, b in ((x - 0.8, y), (x + 0.8, y + 0.16 * math.sin(0.55 * 32))):
        c.circle((a, b), 0.13, n=18, color=INK, fill=INK, width=0.8)


def turning(c, x, y):
    c.circle((x, y), 0.75, n=48, color=GREY, fill="white", width=1.1)
    for s in (-1, 1):
        rect(c, x + s * 0.28, y - 0.13, x + s * 0.68, y + 0.13, INK, LIQUID, 1.0)
    c.circle((x, y), 0.07, n=14, color=INK, fill=INK, width=0.6)


def tube(c, x, y):
    c.path([(x - 0.35, y + 0.75), (x - 0.35, y + 0.35), (x - 0.06, y + 0.15), (x - 0.06, y - 0.6)], color=GREY, width=1.2)
    c.path([(x + 0.35, y + 0.75), (x + 0.35, y + 0.35), (x + 0.06, y + 0.15), (x + 0.06, y - 0.6)], color=GREY, width=1.2)
    rect(c, x - 0.33, y + 0.36, x + 0.33, y + 0.6, None, LIQUID, 0)
    c.circle((x, y - 0.75), 0.07, n=14, color=INK, fill=LIQUID, width=0.8)


@figure("m1-03-check-which-average", size=(FULL, 2.1), aspect="auto", kind="apparatus",
        alt="Five cards with small sketches. 1: the height of a liquid above a wall that holds the chains back. 2: the light that a solution sends to the side. 3: the number of ends in a gram. 4: where the chains stand in a turning cell when nothing "
            "moves any more. 5: the time in which a solution runs through a narrow tube.")
def which(c):
    page(c, FULL, 2.1)
    cards = [(osmosis, ["the height", "over a wall"]), (light, ["the light to", "the side"]), (ends, ["the ends in", "one gram"]),
             (turning, ["the balance in", "a centrifuge"]), (tube, ["the time in a", "narrow tube"])]
    for k, (sketch, words) in enumerate(cards):
        x = 0.1 + 2.66 * k
        frame(c, x, 0.2, x + 2.54, 5.15, SOFT, "white", 1.0)
        say(c, x + 0.25, 4.75, str(k + 1), pos="right", color=GREY)
        sketch(c, x + 1.27, 3.15)
        say(c, x + 1.27, 1.62, words)
        frame(c, x + 0.3, 0.4, x + 2.24, 0.85, GREY, "white", 0.8, "dashed")
    assert coil
