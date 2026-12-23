"""F1, Tables, fig:f1-number-test. The check card: five tests for a number that you calculated."""

import math

from chb.figlib import FULL, figure, tint

BLUE, GREEN, RED, VIOLET, BROWN = "#4C7391", "#0F6868", "#B3471B", "#5B3E8C", "#8A5A12"
CARDS = [("Unit", BLUE, ["What unit", "is left when", "you cancel?"]),
         ("Size", GREEN, ["Is it the right", "power of ten?"]),
         ("Ends", RED, ["What comes at", "the start, and", "much later?"]),
         ("Back", VIOLET, ["Put it into the", "first equation.", "Equal sides?"]),
         ("Twice", BROWN, ["Does another", "way give the", "same number?"])]
WIDE, STEP = 3.0, 3.25

ALT = ("Five cards side by side, each with a small picture and a question. Unit: litres are crossed out and moles are left. Size: "
       "two marks on a ruler of powers of ten, one at the right place and one three steps away. Ends: a falling curve with rings "
       "at its start and far to the right. Back: two bars of the same length. Twice: two paths that meet at one point.")


def unit(c, x):
    c.label((x + 0.92, 4.65), r"\dfrac{\mathrm{mol}}{\mathrm{L}}\times\mathrm{L}", pos="center", color=BLUE, gap=0)
    c.segment((x + 0.42, 4.18), (x + 0.82, 4.58), color="ink", width=0.8)
    c.segment((x + 1.22, 4.44), (x + 1.62, 4.86), color="ink", width=0.8)
    c.label((x + 2.35, 4.65), r"=\mathrm{mol}", pos="center", color=BLUE, gap=0)


def size(c, x):
    c.segment((x + 0.25, 4.4), (x + 2.75, 4.4), width=0.7)
    for k in range(6):
        c.segment((x + 0.25 + 0.5 * k, 4.4), (x + 0.25 + 0.5 * k, 4.62), width=0.7)
    c.point((x + 0.75, 4.4), color=GREEN, r=2.6)
    c.point((x + 2.25, 4.4), color=RED, r=2.6, hollow=True)
    c.path([(x + 2.1, 4.85), (x + 1.5, 5.15), (x + 0.9, 4.85)], color="muted", width=0.6, arrow="->", smooth=True)
    c.text((x + 0.42, 4.0), "$10^0$", size="small")
    c.text((x + 2.6, 4.0), "$10^5$", size="small")


def ends(c, x):
    c.segment((x + 0.3, 3.95), (x + 2.75, 3.95), width=0.6, arrow="->")
    c.segment((x + 0.3, 3.95), (x + 0.3, 5.3), width=0.6, arrow="->")
    c.curve([(x + 0.3 + 2.3 * k / 60, 4.0 + 1.0 * math.exp(-4.0 * k / 60)) for k in range(61)], color=RED)
    c.point((x + 0.3, 5.0), color=RED, r=2.6, hollow=True)
    c.point((x + 2.55, 4.02), color=RED, r=2.6, hollow=True)


def back(c, x):
    for k, color in enumerate((VIOLET, BROWN)):
        c.polygon([(x + 0.4, 4.75 - 0.6 * k), (x + 2.6, 4.75 - 0.6 * k), (x + 2.6, 5.1 - 0.6 * k), (x + 0.4, 5.1 - 0.6 * k)],
                  fill=tint(color, 0.7), color=color, width=0.6)
    for edge in (0.4, 2.6):
        c.segment((x + edge, 3.95), (x + edge, 5.3), color="muted", width=0.4)


def twice(c, x):
    start, end = (x + 0.45, 4.1), (x + 2.55, 5.05)
    c.path([start, (x + 0.6, 4.85), end], color=BROWN, width=1.0, arrow="->", smooth=True)
    c.path([start, (x + 2.2, 4.1), end], color=BLUE, width=1.0, arrow="->", smooth=True)
    c.point(start, r=1.8)
    c.point(end, r=2.4)


@figure("f1-00-number-test", size=(FULL, 1.95), aspect="auto", kind="drawing", alt=ALT)
def card(c):
    for k, ((name, color, words), draw) in enumerate(zip(CARDS, (unit, size, ends, back, twice), strict=True)):
        x = STEP * k
        c.rounded_rect(x, 1.2, x + WIDE, 6.6, 0.25, color=color, width=0.8)
        c.text((x + WIDE / 2, 6.05), f"{k + 1}  {name}", color=color)
        draw(c, x)
        for j, line in enumerate(words):
            c.text((x + WIDE / 2, 3.0 - 0.62 * j), line, size="small")
    c.view(-0.05, 4 * STEP + WIDE + 0.05, 1.15, 6.65)
