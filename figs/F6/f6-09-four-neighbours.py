"""F6, Chapter 9, fig:crd-neighbours. The gap under aluminium with the cards around it. The weights are those of 1869, indium is mended."""

from _f6_09 import GREY, INK, SOFT, SOURCE, card, empty, figure, page, say, tint

WIDTH = 0.9 * 5.3
ROWS = ((("Mg", 0), ("Al", 1), ("Si", 0), ("P", 0)), (("Zn", 2), ("?", 0), ("", 0), ("As", 2)), (("Cd", 0), ("In", 1), ("Sn", 0), ("Sb", 0)))


@figure("f6-09-four-neighbours", size=(WIDTH, 2.05), aspect="auto", kind="periodic-table",
        alt="Three rows of four. Magnesium 24, aluminium 27.4, silicon 28, phosphorus 31. Zinc 65.2, the gap with a question mark, a second empty place, arsenic 75. Cadmium 112, indium 113.4, tin 118, antimony 122. "
            "Aluminium and indium have a blue frame, zinc and arsenic a black one.")
def around(c):
    page(c, WIDTH, 2.05)
    x, y = (lambda j: 2.9 + 1.75 * j), (lambda i: 4.4 - 1.72 * i)
    c.arrow((x(1), y(0) - 0.55), (x(1), y(1) + 0.6), color=SOURCE, width=1.8)
    c.arrow((x(1), y(2) + 0.55), (x(1), y(1) - 0.6), color=SOURCE, width=1.8)
    c.arrow((x(0) + 0.67, y(1)), (x(1) - 0.68, y(1)), color=INK, width=1.8)
    c.path([(x(3) - 0.67, y(1) - 0.35), (x(2) + 0.7, y(1) - 0.35), (x(2) + 0.7, y(1) - 0.72), (x(1) + 0.55, y(1) - 0.72), (x(1) + 0.55, y(1) - 0.52)], color=INK, width=1.4, arrow="->")
    for i, row in enumerate(ROWS):
        for j, (s, kind) in enumerate(row):
            if s in ("", "?"):
                empty(c, x(j), y(i), s, color=SOURCE if s else GREY, fill=tint(SOURCE, 0.9) if s else "white")
            else:
                card(c, x(j), y(i), s, "113.4" if s == "In" else None, color=(SOFT, SOURCE, INK)[kind], width=1.6 if kind else 0.8, ink=INK if kind else "mutedtext")
    say(c, 0.1, y(0), ["the column:", "Al and In"], pos="right", color=SOURCE)
    say(c, 0.1, y(1) + 0.2, ["the row:", "Zn and As"], pos="right")
