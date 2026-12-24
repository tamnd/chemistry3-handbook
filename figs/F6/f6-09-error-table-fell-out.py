"""F6, Chapter 9, fig:crd-error. What the weights by themselves do, and what one mended card and two gaps do."""

from _f6_09 import FULL, GREY, SLIP, SOFT, SOURCE, M, card, empty, figure, page, say, tint

TOP = ("Mg", "Al", "Si", "P", "S", "Cl", "K", "Ca")
ALL = sorted((s for s in M if M["Zn"] <= M[s] <= M["Sr"]), key=M.get)
assert ALL == ["Zn", "As", "In", "Se", "Br", "Rb", "Sr"]
MENDED = ("Zn", "", "", "As", "Se", "Br", "Rb", "Sr")


@figure("f6-09-error-table-fell-out", size=(FULL, 2.95), aspect="auto", kind="periodic-table",
        alt="Two pairs of rows. The upper row of both is magnesium, aluminium, silicon, phosphorus, sulfur, chlorine, potassium, calcium. Above, by weight: zinc, arsenic, indium 75.6, selenium, bromine, rubidium, strontium; only zinc lies under a friend. "
            "Below: zinc, two gaps, arsenic, selenium, bromine, rubidium, strontium, and each lies under a friend. Indium has left for another line.")
def fell(c):
    page(c, FULL, 2.95)
    x = lambda j: 0.75 + 1.7 * j
    for top, title, colour, row in ((7.1, "only the weight", SLIP, ALL), (3.35, "the weight and the behaviour", SOURCE, MENDED)):
        say(c, 0.1, top, title, pos="right", color=colour)
        for j, s in enumerate(TOP):
            card(c, x(j), top - 0.8, s, w=1.3, h=0.92, color=SOFT)
        for j, s in enumerate(row):
            y = top - 2.12
            if not s:
                empty(c, x(j), y, "?", w=1.3, h=0.92, color=SOURCE, fill=tint(SOURCE, 0.9))
                continue
            good = j == 0 or colour == SOURCE
            card(c, x(j), y, s, w=1.3, h=0.92, color=SOURCE if good else SLIP, width=1.4)
            c.segment((x(j), top - 1.27), (x(j), top - 1.65), color=SOURCE if good else SLIP, width=1.6, dash="solid" if good else "dashed")
    say(c, x(7), 7.1 - 2.12, ["one place", "too short"], color=GREY)
    say(c, 0.1, 0.35, "blue: friends", pos="right", color=SOURCE)
    say(c, 2.3, 0.35, "orange: strangers", pos="right", color=SLIP)
    say(c, 13.35, 0.35, "In, mended to 113.4, sits one line lower", pos="left", color=GREY)
