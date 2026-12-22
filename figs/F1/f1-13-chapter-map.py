"""F1, Chapter 13, fig:num-chapter-map. Four ways to a number without a formula, each with a small picture, its strength and its weak side."""

import math

from _f1_13 import FOURTH, MINUS, PLUS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WORDS = (("halving", ROOT, ("a number", "It is slow and safe.", "Three to four", "guesses a digit.")),
         ("the tangent", FOURTH, ("a number", "It doubles the digits.", "It can jump", "to a wrong root.")),
         ("forward steps", PLUS, ("a curve", "They need no equation.", "They explode when", "the step is too long.")),
         ("backward steps", MINUS, ("a curve", "They stay calm.", "An equation at each", "step; can be wrong.")))


def up(x):
    return 0.28 * x * x + 0.2 * x - 1.6


def fall(x):
    return 3.8 * math.exp(-0.7 * x)


@figure("f1-13-chapter-map", size=(FULL, 2.8), kind="drawing",
        alt="Four small pictures. Halving: a curve that crosses a line and intervals that get shorter; it finds a number, is safe and needs three to four guesses for a digit. "
            "The tangent: a straight line from the curve to the level line; it finds a number, doubles the digits and can jump to a wrong root. "
            "Forward steps: a chain below a falling curve; they follow a curve, need no equation and explode when the step is too long. "
            "Backward steps: a chain above the curve; they follow a curve, stay calm, need an equation at each step, and can be calm and wrong.")
def chapter_map(c):
    for i, (head, col, lines) in enumerate(WORDS):
        x0 = 5.5 * i
        f = ph.Frame(c, (0, 4), (-2, 4) if i < 2 else (0, 4.2), box=(x0, 4.0, x0 + 4.4, 7.8))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.text((x0, 8.8), head, pos="right", gap=0, color=col)
        if i < 2:
            c.path([f(0, 0), f(4, 0)], width=0.6, color="muted")
            c.curve(f.fn(up, 0, 3.95), color="ink", width=1.5)
        else:
            c.curve(f.fn(fall, 0, 4), color="ink", width=1.5)
        if i == 0:
            for k, (a, b) in enumerate(((0, 4), (2, 4), (2, 3), (2, 2.5))):
                c.path([f(a, 3.7 - 0.55 * k), f(b, 3.7 - 0.55 * k)], color=col, width=2.0)
        elif i == 1:
            x = 3.6
            z = x - up(x) / (0.56 * x + 0.2)
            c.path([f(x, up(x)), f(z, 0)], color=col, width=1.4)
            c.points([f(x, up(x)), f(z, 0)], color=col, r=2.6)
        else:
            factor = 1 - 0.7 if i == 2 else 1 / 1.7
            pts = [f(k, 3.8 * factor ** k) for k in range(5)]
            c.path(pts, color=col, width=1.3)
            c.points(pts, color=col, r=2.4)
        for k, words in enumerate(lines):
            c.text((x0, 3.1 - 0.95 * k), words, pos="right", gap=0)
    c.view(-0.3, 21.4, -0.3, 9.2)
