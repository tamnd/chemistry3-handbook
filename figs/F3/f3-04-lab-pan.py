"""F3, Chapter 4, fig:tru-lab-pan. The three weighings of the home lab, with simulated displays."""

from _f3_04 import READ, kitchen_scale, tint

from chb.figlib import FULL, figure

CUP, BOX, COIN = 205.12, 87.62, 7.52          # made up, in g; the scale has a step of 0.1 g and rounds
R1, R2, R12 = round(CUP + COIN, 1), round(BOX + COIN, 1), round(CUP + BOX + COIN, 1)
assert (R1, R2, R12, round(R1 + R2 - R12, 1), round(COIN, 1)) == (212.6, 95.1, 300.3, 7.4, 7.5)


def cup(c, x, y):
    c.path([(x + 0.95, y + 1.5), (x + 1.5, y + 1.4), (x + 1.4, y + 0.6), (x + 0.82, y + 0.55)], color=READ, width=1.6)
    c.polygon([(x - 0.8, y), (x + 0.8, y), (x + 1.0, y + 1.9), (x - 1.0, y + 1.9)], fill=tint(READ, 0.6), color=READ, width=0.9)


def box(c, x, y):
    c.polygon([(x - 0.95, y), (x + 0.95, y), (x + 0.95, y + 1.3), (x - 0.95, y + 1.3)], fill=tint("#8A5A00", 0.6), color="#8A5A00",
              width=0.9)


@figure("f3-04-lab-pan", size=(FULL, 1.75), kind="apparatus",
        alt="Three kitchen scales, each with a card on the pan and a coin under the card. The first carries a cup and shows "
            "212.6 grams, the second a box and 95.1 grams, the third the cup and the box and 300.3 grams.")
def lab_pan(c):
    for i, (value, what, name) in enumerate(((R1, "c", r"R_1"), (R2, "b", r"R_2"), (R12, "cb", r"R_{12}"))):
        x = 7.6 * i
        top = kitchen_scale(c, x, 0, f"{value:.1f} g", w=6.4, coin=True)
        if what == "c":
            cup(c, x, top)
        elif what == "b":
            box(c, x, top)
        else:
            cup(c, x - 1.2, top)
            box(c, x + 1.5, top)
        c.label((x, -0.65), name, pos="center")
    c.text((-3.1, 3.55), "card", pos="center")
    c.segment((-2.75, 3.25), (-2.2, 2.3), color="muted", width=0.7)
    c.text((3.9, 3.55), "coin", pos="center", color="#B3471B")
    c.segment((3.9, 3.2), (7.05, 2.0), color="#B3471B", width=0.7)
