"""T4, Chapter 7: where the chlorine goes and what is left of it in the thing you buy."""

from _t4_07 import arrow, band, CHLORINE_INK, GREY, MASS, page, panel, ROUND, SALT_INK, says, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-where-chlorine-stays", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three bands leave a box with the word chlorine: 63 percent to compounds of carbon, 19 percent to bleaches and water, 18 percent to other compounds. At the right three frames. It stays: a pipe of PVC. It only passed through: foam, clear hard plastic, many medicines, white pigment. It guards: drinking water.")
def f(c):
    page(c, FULL, H)
    total, x0, x1 = 4.2, 2.0, 5.2
    inner, outer = 3.6 + total / 2, 6.6
    for name, share, ink in (("compounds of carbon", 63, CHLORINE_INK), ("other compounds", 18, GREY), ("bleaches and water", 19, SALT_INK)):
        wide = total * share / 100
        band(c, (x0, inner - wide / 2), (x1, outer - wide / 2), wide, ink)
        words(c, (x0 + x1) / 2 + 0.02, (inner + outer) / 2 - wide / 2 + (0.1 if share > 50 else 0), [name, f"{share} percent"] if share > 50 else f"{name}, {share}")
        if share > 50:
            carbon = outer - wide / 2
        elif share == 19:
            guard = outer - wide / 2
        inner -= wide
        outer -= wide + 0.55
    panel(c, 0.3, 3.6 - total / 2, 2.0, 3.6 + total / 2, CHLORINE_INK, 0.8)
    words(c, 1.15, 3.6, ["chlorine", "of a year"])
    for y0, y1, head, ink in ((5.35, 7.2, "it stays", CHLORINE_INK), (2.35, 5.0, "it only passed through", ROUND), (0.75, 2.0, "it guards", SALT_INK)):
        panel(c, 6.9, y0, 13.2, y1, ink, 0.95)
        words(c, 7.1, y1 - 0.35, head, pos="right", colour=ink)
    arrow(c, [(5.3, carbon + 0.5), (6.8, 6.3)], colour=CHLORINE_INK)
    arrow(c, [(5.3, carbon - 0.3), (6.8, 3.9)], colour=ROUND)
    arrow(c, [(5.3, guard), (6.8, 1.4)], colour=SALT_INK)
    c.polygon([(9.6, 5.75), (12.4, 5.75), (12.4, 6.35), (9.6, 6.35)], fill=tint(GREY, 0.75), color=GREY, width=0.9)
    c.circle((12.4, 6.05), 0.3, fill="#ffffff", color=GREY, width=0.9)
    words(c, 8.4, 5.95, "a pipe of PVC")
    for x, y, text in ((8.5, 3.9, "foam of a mattress"), (11.5, 3.9, "hard clear plastics"), (8.5, 3.0, "many medicines"), (11.5, 3.0, "white pigment")):
        words(c, x, y, text)
    words(c, 10.7, 1.15, "the drinking water of a town")
    says(c, 13.3, 0.3, "drawn, the bands to scale")
