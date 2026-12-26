"""E2, Chapter 7: the analysis of the Mississippi in milligrams and in millimoles of charge."""

from _e2_07 import COMPUTED, FINE, FULL, GREY, IONS, MINUS, MISSISSIPPI, PLUS, SPELL, card, charge, figure, page, table, tint, words

H = 3.15


@figure("e2-07-count-the-charges", size=(FULL, H), kind="drawing",
        alt="A table in two blocks. The plus ions: calcium 38 milligrams, 1.90 millimoles of charge; magnesium 10, 0.82; sodium 20, 0.87; potassium 2.9, 0.07; the sum is 3.66. The minus ions: hydrogencarbonate 113, 1.85; sulfate 51, 1.06; chloride 24, 0.68; fluoride 0.3, 0.02; nitrate 2.4, 0.04; the sum is 3.65. Beside each charge stands a bar as long as the charge.")
def draw(c):
    page(c, FULL, H)
    for x0, side, name in ((0.1, PLUS, "plus ions"), (6.95, MINUS, "minus ions")):
        rows_ = [i for i in side if i in MISSISSIPPI]
        total = sum(charge(i, MISSISSIPPI[i]) for i in rows_)
        cells = [(SPELL[i], f"{MISSISSIPPI[i]:g}", (f"{charge(i, MISSISSIPPI[i]):.2f}", IONS[i][1])) for i in rows_]
        words(c, x0 + 0.1, 7.6, r"\large " + name, pos="right")
        ys = table(c, (x0 + 0.1, x0 + 3.95, x0 + 5.0), 6.65, 0.66, cells, right=(1, 2), x1=(x0, x0 + 6.35))
        words(c, x0 + 3.95, 7.15, "mg", "muted", pos="left", size=FINE)
        words(c, x0 + 5.0, 7.15, "mmol", "muted", pos="left", size=FINE)
        for i, y in zip(rows_, ys, strict=True):
            w = 0.62 * charge(i, MISSISSIPPI[i])
            c.polygon([(x0 + 5.12, y - 0.18), (x0 + 5.12 + w, y - 0.18), (x0 + 5.12 + w, y + 0.18), (x0 + 5.12, y + 0.18)], fill=tint(IONS[i][1], 0.55), color=IONS[i][1], width=0.8)
        c.segment((x0, 3.0), (x0 + 6.35, 3.0), width=0.9)
        words(c, x0 + 0.1, 2.6, "sum of the charges", pos="right")
        words(c, x0 + 5.0, 2.6, f"{total:.2f}", pos="left")
        words(c, x0 + 0.1, 1.95, "sum of the weights", GREY, pos="right")
        words(c, x0 + 3.95, 1.95, f"{sum(MISSISSIPPI[i] for i in rows_):.0f}", GREY, pos="left")
    card(c, 1.6, 0.25, 11.86, 1.35, color=COMPUTED)
    words(c, 6.73, 0.8, "The weights differ, 71 against 191. The charges agree to 0.2 percent.")
