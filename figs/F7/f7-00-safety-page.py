"""F7, The kit and the rules, fig:f7-safety-page. The rules of the home labs in eight small pictures."""

import math

from _f7 import page

from chb.figlib import FULL, figure, tint

COLOURS = "real"
RED, EDGE, SKIN, GLASS, CLAY, WOOD, FOIL = "#B3261E", "#5A6470", "#F1D3B8", "#BFD9EC", "#C9855B", "#C8A165", "#DCE3EA"
WORDS = [("the number", "on the wall"), ("glasses on, when", "the box says so"), ("no sun, lamp or", "laser in a mirror"), ("then mirrors go", "into the dark"),
         ("clay on each", "free end"), ("clay is no food,", "wash your hands"), ("scissors stay", "on the table"), ("no candle,", "no stove")]
HIGH = 2.75


def no(c, x, y, r=1.0):
    c.circle((x, y), r, color=RED, width=1.8)
    u = r * math.cos(math.pi / 4)
    c.segment((x - u, y + u), (x + u, y - u), color=RED, width=1.8)


def number(c, x, y):
    c.polygon([(x - 0.95, y - 0.75), (x + 0.95, y - 0.75), (x + 0.95, y + 0.85), (x - 0.95, y + 0.85)], fill="white", color=EDGE, width=1.2)
    c.circle((x, y + 0.85), 0.07, fill=RED, color=None)
    c.text((x, y + 0.35), r"\strut emergency", size="small", gap=0)
    c.segment((x - 0.7, y - 0.35), (x + 0.7, y - 0.35), color="ink", width=0.9)


def glasses(c, x, y):
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.55 - 0.45, y - 0.34, x + s * 0.55 + 0.45, y + 0.34, 0.22, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.0, y + 0.1), (x + s * 1.28, y + 0.25)], color=EDGE, width=1.5)
    c.segment((x - 0.1, y + 0.05), (x + 0.1, y + 0.05), color=EDGE, width=1.5)


def mirror(c, x, y):
    c.circle((x - 0.5, y + 0.5), 0.2, fill="#F2B705", color=None)
    for k in range(8):
        a = math.pi * k / 4
        c.segment((x - 0.5 + 0.27 * math.cos(a), y + 0.5 + 0.27 * math.sin(a)), (x - 0.5 + 0.38 * math.cos(a), y + 0.5 + 0.38 * math.sin(a)), color="#F2B705", width=1.4)
    c.polygon([(x + 0.12, y - 0.62), (x + 0.36, y - 0.62), (x + 0.36, y + 0.5), (x + 0.12, y + 0.5)], fill=FOIL, color=EDGE, width=1.2)
    c.path([(x - 0.28, y + 0.34), (x + 0.1, y + 0.02)], color="#C98B00", width=1.3)
    c.path([(x + 0.1, y + 0.02), (x - 0.55, y - 0.42)], color="#C98B00", width=1.3, arrow="->")
    no(c, x, y, 0.95)


def drawer(c, x, y):
    c.polygon([(x - 1.05, y - 0.75), (x + 1.05, y - 0.75), (x + 1.05, y + 0.12), (x - 1.05, y + 0.12)], fill="#E3D5C0", color=EDGE, width=1.3)
    c.circle((x, y - 0.32), 0.09, fill=EDGE, color=None)
    c.polygon([(x - 0.5, y + 0.12), (x + 0.5, y + 0.12), (x + 0.5, y + 0.8), (x - 0.5, y + 0.8)], fill=FOIL, color=EDGE, width=1.2)
    c.path([(x + 0.8, y + 0.85), (x + 0.8, y + 0.28)], color=EDGE, width=1.5, arrow="->")


def stick(c, x, y):
    for a in (35, 145, 270):
        p = (x + 0.75 * math.cos(math.radians(a)), y + 0.05 + 0.75 * math.sin(math.radians(a)))
        c.segment((x, y + 0.05), p, color=WOOD, width=2.6)
        c.circle(p, 0.15, fill=CLAY, color=EDGE, width=0.9)
    c.circle((x, y + 0.05), 0.26, fill=CLAY, color=EDGE, width=1.0)


def food(c, x, y):
    c.circle((x, y + 0.25), 0.42, fill=SKIN, color=EDGE, width=1.2)
    c.circle((x + 0.2, y + 0.1), 0.09, fill="white", color=EDGE, width=1.0)
    c.circle((x + 0.45, y - 0.25), 0.18, fill=CLAY, color=EDGE, width=0.9)
    c.circle((x + 0.12, y + 0.36), 0.04, fill=EDGE, color=None)
    no(c, x + 0.1, y + 0.02, 0.9)


def scissors(c, x, y):
    c.segment((x - 0.15, y), (x + 0.95, y + 0.34), color=EDGE, width=3.2)
    c.segment((x - 0.15, y + 0.34), (x + 0.95, y), color=EDGE, width=3.2)
    for d in (-0.1, 0.46):
        c.circle((x - 0.42, y + d), 0.24, color=RED, fill="white", width=2.6)
    c.circle((x + 0.4, y + 0.17), 0.05, fill="white", color=None)
    c.polygon([(x - 1.15, y - 0.55), (x + 1.15, y - 0.55), (x + 1.15, y - 0.4), (x - 1.15, y - 0.4)], fill="#E3D5C0", color=EDGE, width=1.2)
    for s in (-1, 1):
        c.segment((x + s * 0.95, y - 0.55), (x + s * 0.95, y - 0.9), color=EDGE, width=2.0)


def flame(c, x, y):
    c.polygon([(x - 0.2, y - 0.75), (x + 0.2, y - 0.75), (x + 0.2, y - 0.1), (x - 0.2, y - 0.1)], fill="#F4EBD0", color=EDGE, width=1.0)
    for k, ink in ((0.62, "#E8833A"), (0.34, "#F7D774")):
        left = [(x - 0.42 * k * math.sin(math.pi * u ** 0.6), y - 0.05 + 1.2 * k * u) for u in [i / 24 for i in range(25)]]
        c.polygon(left + [(2 * x - a, b) for a, b in reversed(left)], fill=ink, color=None)
    no(c, x, y, 0.95)


@figure("f7-00-safety-page", size=(FULL, HIGH), kind="drawing",
        alt="Eight small pictures. A sheet on the wall with a line for the emergency number. Safety glasses. A mirror that sends the light of the sun back, crossed out. A mirror that goes into a drawer. A model of toothpicks with a ball of clay on each free end. "
            "A face with a piece of clay at its mouth, crossed out. Scissors on a table. A candle, crossed out.")
def eight(c):
    page(c, FULL, HIGH)
    for k, draw in enumerate((number, glasses, mirror, drawer, stick, food, scissors, flame)):
        x, y = 1.72 + 3.34 * (k % 4), 5.75 - 3.45 * (k // 4)
        draw(c, x, y)
        for i, w in enumerate(WORDS[k]):
            c.text((x, y - 1.25 - 0.44 * i), r"\strut " + w, size="small", gap=0)
