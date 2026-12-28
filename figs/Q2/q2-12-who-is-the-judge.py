"""Q2, Chapter 12, fig:err-judge. Four reasons for a gap between a computed and a tabulated number."""
from _q2_12 import BAD, FORCE, FULL, GOOD, INK, MEASURED, STRUT, box, card, figure, lines, num, page, tint


@figure("q2-12-who-is-the-judge", size=(FULL, 3.2), kind="drawing",
        alt="Four cards. A poor method: 54 beside 61, and the first number is marked. A poor reference: minus 3.76 in the table, and the number in the table is marked. Another quantity: an energy with nuclei at rest beside a heat at 298 K. Another molecule: one shape in the gas beside all shapes in a liquid.")
def chart(c):
    page(c, FULL, 3.2)
    cards = (("a poor method", "the program answers badly", ("computed", num(-14.2, 1)), ("table", num(-20.9, 1)), 0, "ethanol, gas to water, kJ/mol"),
             ("a poor reference", "the table is wrong", ("computed", num(2.31)), ("table", num(-3.76)), 1, "the line of the opening, kcal/mol"),
             ("another quantity", "same unit, other meaning", ("computed", "$E$, nuclei at rest"), ("table", "heat at 298 K"), 2, "both in kJ/mol"),
             ("another molecule", "same name, other state", ("computed", "one shape, gas"), ("table", "all shapes, liquid"), 2, "both with one name"))
    for i, (head, words, a, b, bad, foot) in enumerate(cards):
        x, y = 0.1 + 6.73 * (i % 2), 4.2 - 4.05 * (i // 2)
        card(c, x, y, x + 6.53, y + 3.8, color="muted")
        lines(c, x + 3.26, y + 3.4, head)
        lines(c, x + 3.26, y + 2.95, words, color="muted", size="footnotesize")
        for k, (who, v) in enumerate((a, b)):
            col = BAD if bad == k else INK
            box(c, x + 0.2 + 3.16 * k, y + 0.95, x + 3.17 + 3.16 * k, y + 2.5, who, v, color=col, step=0.6)
        c.text((x + 3.26, y + 1.72), r"$\neq$", gap=0)
        lines(c, x + 3.26, y + 0.45, foot, color="muted", size="footnotesize")
