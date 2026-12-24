"""F6, Chapter 9, fig:crd-check-other-gap. The gap at 70 with the cards around it. The weights are those of 1869."""

from _f6_09 import GREY, SOFT, SOURCE, card, empty, figure, page, tint

WIDTH = 0.9 * 5.3
ROWS = (("Mg", "Al", "Si", "P", "S"), ("Zn", "", "?", "As", "Se"), ("Cd", "In", "Sn", "Sb", "Te"))


@figure("f6-09-check-other-gap", size=(WIDTH, 1.45), aspect="auto", kind="periodic-table",
        alt="Three rows of five. Mg 24, Al 27.4, Si 28, P 31, S 32. Zn 65.2, an empty place, the gap with a question mark, As 75, Se 79.4. Cd 112, In 113.4, Sn 118, Sb 122, Te 128. The four neighbours silicon, tin, zinc and arsenic have dark frames.")
def other(c):
    page(c, WIDTH, 1.45)
    for i, row in enumerate(ROWS):
        for j, s in enumerate(row):
            x, y = 3.05 + 1.5 * j, 3.05 - 1.2 * i
            if s in ("", "?"):
                empty(c, x, y, s, color=SOURCE if s else GREY, fill=tint(SOURCE, 0.9) if s else "white")
            else:
                near = s in ("Si", "Sn", "Zn", "As")
                card(c, x, y, s, "113.4" if s == "In" else None, color="ink" if near else SOFT, width=1.5 if near else 0.8, ink="ink" if near else "mutedtext")
