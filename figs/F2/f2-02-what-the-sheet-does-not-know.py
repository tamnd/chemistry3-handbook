"""F2, Chapter 2, fig:lbl-what-the-sheet-does-not-know. What stands in the sheet, and four things that only the reader knows."""

from _f2_label import GLASS, LIQUID, MARK, STEEL, card, left, tint

from chb.figlib import FULL, figure


def beaker(c, x, y, w, h, level):
    c.path([(x - w / 2 + 0.04, y + 0.04), (x + w / 2 - 0.04, y + 0.04), (x + w / 2 - 0.04, y + level), (x - w / 2 + 0.04, y + level)], closed=True,
           fill=tint(LIQUID, 0.55), color=None)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=GLASS, width=1.4)


def tank(c, x, y, w, h):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.2, fill=tint(STEEL, 0.6), color=STEEL, width=1.2)
    for k in (0.33, 0.67):
        c.segment((x - w / 2, y + k * h), (x + w / 2, y + k * h), color=STEEL, width=1.0)


def room(c, x, y, w, h):
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], closed=True, fill="white", width=1.2)
    c.path([(x + 0.1 * w, y + 0.4 * h), (x + 0.4 * w, y + 0.4 * h), (x + 0.4 * w, y + 0.8 * h), (x + 0.1 * w, y + 0.8 * h)], closed=True,
           fill=tint(LIQUID, 0.8), width=0.8)
    c.path([(x - 0.38 * w, y), (x - 0.38 * w, y + 0.7 * h), (x - 0.12 * w, y + 0.7 * h), (x - 0.12 * w, y)], width=0.8)


def plate(c, x, y):
    c.rounded_rect(x - 0.75, y, x + 0.75, y + 0.38, 0.06, fill=tint(STEEL, 0.5), color=STEEL, width=1.0)
    c.segment((x - 0.65, y + 0.45), (x + 0.65, y + 0.45), color="#B3471B", width=2.4)
    beaker(c, x, y + 0.52, 0.8, 0.85, 0.45)


def glove(c, x, y):
    pts = [(-0.36, 0.0), (0.36, 0.0), (0.36, 0.55), (0.72, 0.85), (0.6, 1.02), (0.34, 0.86), (0.34, 1.5), (0.17, 1.5), (0.13, 0.98), (0.1, 1.62), (-0.08, 1.62),
           (-0.09, 0.98), (-0.13, 1.52), (-0.3, 1.52), (-0.29, 0.9), (-0.36, 1.28), (-0.5, 1.24), (-0.42, 0.6)]
    c.path([(x + a, y + b) for a, b in pts], closed=True, fill=tint(MARK, 0.65), color=MARK, width=1.1)
    c.segment((x - 0.36, y + 0.12), (x + 0.36, y + 0.12), color=MARK, width=0.8)


@figure("f2-02-what-the-sheet-does-not-know", size=(FULL, 2.6), kind="drawing",
        alt="Left, a sheet of paper: what the liquid can do, its values, what it reacts with, first aid. Right, four drawings with questions: a small beaker "
            "beside a tank, how much? A room, how large, and does the air move? A beaker on a hot plate, how warm? A glove, which one, and for how "
            "long?")
def does_not_know(c):
    c.view(0, 13.4, 0, 6.55)
    c.text((2.3, 6.2), "the sheet knows", size="normalsize", color=MARK, gap=0)
    c.text((9.0, 6.2), "only you know", size="normalsize", color=MARK, gap=0)
    card(c, 0.3, 0.2, 4.3, 5.8, r=0.05)
    for i, w in enumerate((["what the liquid", "can do"], ["its numbers"], ["what it", "reacts with"], ["first aid"])):
        y = 5.2 - 1.32 * i
        c.point((0.7, y), color=MARK)
        left(c, 1.0, y, w)
    for i, words in enumerate(("How much?", "How large is the room?", "How warm?", "Which glove, how long?")):
        x0, y0 = 4.75 + 4.35 * (i % 2), 3.1 - 2.9 * (i // 2)
        card(c, x0, y0, x0 + 4.2, y0 + 2.7, color="muted")
        c.text((x0 + 2.1, y0 + 0.35), words, gap=0)
        x, y = x0 + 2.1, y0 + 0.75
        if i == 0:
            beaker(c, x - 1.0, y, 0.45, 0.5, 0.25)
            tank(c, x + 0.6, y, 1.2, 1.6)
        elif i == 1:
            room(c, x, y, 2.6, 1.65)
        elif i == 2:
            plate(c, x, y + 0.1)
        else:
            glove(c, x, y)
