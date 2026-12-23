"""P3, Chapter 3, fig:tab-hard. The formation of benzoic acid between two fires, to scale."""

from _p3_03 import HEAT, STOCK, STRUT, WORK, level, page, step, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
FIRE_ACID = -3226.8
ENDS = 7 * -393.51 + 3 * -285.83
ACID = ENDS - FIRE_ACID


@figure("p3-03-hard-to-run", size=(W, 3.15), aspect="auto", kind="graph",
        alt="Three levels to scale. The elements at 0, benzoic acid at minus 385, and carbon dioxide with water at minus 3612 kJ/mol. A long arrow goes down from the "
            "elements, another from the acid, and a short dashed arrow with a question mark from the elements to the acid.")
def hard(c):
    page(c, W, 3.15)
    assert round(ENDS) == -3612 and round(ACID, 1) == -385.3
    y = lambda h: 7.0 + 5.9 * h / 3612.06
    level(c, 0.6, 11.7, y(0))
    words(c, 0.6, y(0) + 0.5, r"$7\,\mathrm{C} + 3\,\mathrm{H_2} + 8\frac{1}{2}\,\mathrm{O_2}$", pos="right")
    words(c, 11.7, y(0) + 0.45, "the elements", STOCK, pos="left")
    level(c, 6.6, 11.7, y(ACID))
    words(c, 11.7, y(ACID) - 0.42, r"$\mathrm{C_7H_6O_2} + 7\frac{1}{2}\,\mathrm{O_2}$", pos="left")
    level(c, 0.6, 11.7, y(ENDS))
    words(c, 6.2, y(ENDS) - 0.42, r"$7\,\mathrm{CO_2} + 3\,\mathrm{H_2O(l)}$")
    step(c, 2.3, y(0), y(ENDS), "$-3612.1$", colour=HEAT)
    words(c, 2.42, y(-1806) - 0.55, "burn the elements", HEAT, pos="right")
    step(c, 7.4, y(ACID), y(ENDS), "$-3226.8$", colour=HEAT)
    words(c, 7.52, y(-2000) - 0.55, "burn the acid", HEAT, pos="right")
    c.arrow((6.2, y(0)), (6.2, y(ACID)), color=WORK, width=1.6, dash="dashed")
    c.text((6.05, y(ACID / 2)), STRUT + r"$-385.3$", color=WORK, pos="left", gap=0)
    c.segment((5.9, y(ACID)), (6.6, y(ACID)), color="muted", width=0.7, dash="dotted")
