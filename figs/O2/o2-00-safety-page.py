"""O2, The kit and the safety page, fig:o2-safety-page. The six rules of the three home labs as small pictures."""

import math

from _o2 import STRUT, page

from chb.figlib import FULL, figure, tint

H = 3.0
COLOURS = "real"
RED, GLASS, GREY = "#B3261E", "#5A6470", "#8A8F98"
WORDS = [("ask about", "allergies first"), ("nothing from a", "lab is food"), ("nothing else", "on the table"), ("no flame, no stove,", "no closed vessel"),
         ("an adult handles knife", "and fish; nobody under six"), ("the number", "on the wall")]


def no(c, x, y, r=1.0):
    c.circle((x, y), r, color=RED, width=1.8)
    c.segment((x - r * math.cos(0.785), y + r * math.sin(0.785)), (x + r * math.cos(0.785), y - r * math.sin(0.785)), color=RED, width=1.8)


def round_line(x, y, a, b, n=48):
    return [(x + a * math.cos(2 * math.pi * k / n), y + b * math.sin(2 * math.pi * k / n)) for k in range(n)]


def allergies(c, x, y):
    c.path(round_line(x - 0.15, y + 0.62, 0.72, 0.36), closed=True, fill="#9DB4C0", color=GLASS, width=1.0)
    c.polygon([(x + 0.5, y + 0.62), (x + 1.0, y + 0.95), (x + 1.0, y + 0.29)], fill="#9DB4C0", color=GLASS, width=1.0)
    c.circle((x - 0.55, y + 0.7), 0.055, fill="ink", color=None)
    c.path([(x - 0.3, y + 0.85), (x - 0.22, y + 0.62), (x - 0.3, y + 0.42)], color=GLASS, width=0.9)
    c.path([(x + 0.72 + 0.3 * u, y + 1.42 + 0.3 * v) for u, v in ((-1.3, 0.0), (-0.6, 0.55), (0.2, 0.72), (0.85, 0.45), (1.05, 0.0), (0.85, -0.45), (0.2, -0.72), (-0.6, -0.55))],
           closed=True, smooth=True, fill="#B07A45", color="#6B4423", width=0.9)
    for v in (-0.3, 0.0, 0.3):
        c.segment((x + 0.52, y + 1.42 + 0.3 * v), (x + 0.94, y + 1.42 + 0.36 * v), color="#6B4423", width=0.6)
    c.text((x - 0.35, y + 1.45), "?", color=RED, size="large", gap=0)


def cup(c, x, y):
    c.rounded_rect(x - 1.1, y + 0.1, x + 1.1, y + 1.55, 0.18, fill=tint("#5B8DB8", 0.75), color=GLASS, width=1.3)
    c.rounded_rect(x - 0.95, y + 0.3, x + 0.95, y + 1.3, 0.06, fill="white", color=GLASS, width=1.0)
    c.text((x, y + 1.03), STRUT + "LAB,", size="small", gap=0)
    c.text((x, y + 0.6), STRUT + "do not eat", size="small", gap=0)


def bottle(c, x, y):
    c.polygon([(x - 0.42, y + 0.15), (x + 0.42, y + 0.15), (x + 0.42, y + 1.12), (x + 0.16, y + 1.35), (x + 0.16, y + 1.65), (x - 0.16, y + 1.65), (x - 0.16, y + 1.35), (x - 0.42, y + 1.12)],
              fill="white", color=GLASS, width=1.2)
    for dy in (0.42, 0.62, 0.82):
        c.segment((x - 0.24, y + dy), (x + 0.24, y + dy), color=GLASS, width=0.8)
    no(c, x, y + 0.9)


def flame(c, x, y):
    for k, colour in ((1.0, "#E08A1E"), (0.5, "#F7D26A")):
        pts = [(k * 0.62 * math.sin(t) * math.sin(t / 2) ** 1.6, k * (0.72 + 0.72 * math.cos(t))) for t in [2 * math.pi * i / 60 for i in range(60)]]
        c.path([(x + u, y + 0.2 + v) for u, v in pts], closed=True, fill=colour, color=None)
    no(c, x, y + 0.9)


def knife(c, x, y):
    c.polygon([(x - 1.15, y + 1.0), (x - 0.02, y + 1.0), (x - 0.02, y + 1.38), (x - 0.75, y + 1.3)], fill="#D5DADF", color=GLASS, width=1.0)
    c.rounded_rect(x - 0.02, y + 1.02, x + 0.75, y + 1.32, 0.08, fill="#7A5230", color=None)
    c.path(round_line(x - 0.35, y + 0.42, 0.62, 0.24), closed=True, fill="#E9B7A6", color=GLASS, width=1.0)
    for s in (-0.25, 0.0, 0.25):
        c.path([(x - 0.42 + s, y + 0.6), (x - 0.32 + s, y + 0.42), (x - 0.42 + s, y + 0.24)], color="white", width=1.1)


def number(c, x, y):
    c.polygon([(x - 0.95, y + 0.1), (x + 0.95, y + 0.1), (x + 0.95, y + 1.8), (x - 0.95, y + 1.8)], fill="white", color=GLASS, width=1.2)
    c.text((x, y + 1.4), STRUT + "poison", size="small", gap=0)
    c.text((x, y + 1.0), STRUT + "centre", size="small", gap=0)
    c.segment((x - 0.65, y + 0.45), (x + 0.65, y + 0.45), color="ink", width=0.9)


@figure("o2-00-safety-page", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six small pictures with their rules. A fish and a nut with a question mark: ask about allergies first. A cup with the label LAB, do not eat. A bottle, crossed out. "
            "A flame, crossed out. A knife over a piece of raw fish: an adult handles both. A sheet with the words poison centre and a line for the number.")
def rules(c):
    page(c, FULL, H)
    for i, (draw, (a, b)) in enumerate(zip((allergies, cup, bottle, flame, knife, number), WORDS, strict=True)):
        x, y = 2.24 + 4.49 * (i % 3), 5.3 - 3.75 * (i // 3)
        draw(c, x, y)
        c.text((x, y - 0.55), f"{STRUT}{i + 1}  {a}", gap=0)
        c.text((x, y - 1.0), STRUT + b, gap=0)
