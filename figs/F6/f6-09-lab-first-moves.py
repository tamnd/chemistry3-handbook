"""F6, Chapter 9, fig:crd-first-moves. Three first moves of the game with the cards of 1869."""

from _f6_09 import FULL, GREY, SLIP, SOFT, SOURCE, card, figure, page, say

TITLES = ("one line", "the first break", "the first long line")
ONE = ("Li", "Be", "B", "C", "N", "O", "F", "Na")
LONG = (("Li", "Be", "B", "C"), ("Na", "Mg", "Al", "Si"), ("K", "Ca", "Ti", "V", "Cr", "Mn"))


@figure("f6-09-lab-first-moves", size=(FULL, 1.95), aspect="auto", kind="periodic-table",
        alt="Three panels. Left: the cards from lithium to sodium one after the other, in one line that is folded at the edge of the panel. Middle: sodium lies under lithium and magnesium under beryllium. "
            "Right: potassium and calcium lie under sodium and magnesium, and titanium, vanadium, chromium and manganese follow without a friend above them.")
def moves(c):
    page(c, FULL, 1.95)
    put = lambda x, y, s, colour=SOFT, ink="ink": card(c, x, y, s, w=0.78, h=0.86, color=colour, width=1.3 if colour != SOFT else 0.8, size="footnotesize", ink=ink)
    x0 = (0.05, 4.05, 8.05)
    for x, title, w in zip(x0, TITLES, (3.8, 3.8, 5.36), strict=True):
        c.rounded_rect(x, 0.05, x + w, 4.35, 0.12, color=GREY, width=0.8)
        say(c, x + w / 2, 4.65, title)
    for k, s in enumerate(ONE):
        put(x0[0] + 0.55 + 0.9 * (k % 4), 3.3 - 1.75 * (k // 4), s)
    x = x0[0] + 0.55
    c.path([(x + 2.7, 2.83), (x + 2.7, 2.42), (x, 2.42), (x, 2.02)], color=GREY, width=1.2, arrow="->")
    for i, row in enumerate((ONE[:4], ("Na", "Mg"))):
        for j, s in enumerate(row):
            put(x0[1] + 0.55 + 0.9 * j, 3.3 - 1.75 * i, s, SOURCE if j == 0 else SOFT)
    c.arrow((x0[1] + 0.55, 2.02), (x0[1] + 0.55, 2.8), color=SOURCE, width=1.6)
    say(c, x0[1] + 0.8, 2.42, "an old friend", pos="right", color=SOURCE)
    for i, row in enumerate(LONG):
        for j, s in enumerate(row):
            put(x0[2] + 0.5 + 0.87 * j, 3.65 - 1.05 * i, s, SLIP if j > 1 and i == 2 else SOFT)
    say(c, x0[2] + 3.55, 3.05, ["nobody", "above?"], pos="right", color=SLIP)
    c.arrow((x0[2] + 4.2, 2.42), (x0[2] + 4.2, 2.03), color=SLIP, width=1.2)
    say(c, x0[2] + 0.2, 0.5, "How far would you go on?", pos="right", color=GREY)
