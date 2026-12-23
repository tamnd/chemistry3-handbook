"""P3, Chapter 14, fig:cou-glucose-and-atp. The step of the sugar, the step of ATP and their sum."""

from _p3_14 import FULL, GIBBS, PAY, UP, figure, level, page, step, words

W, H = 0.9 * FULL, 2.9
SUGAR, ATP = 12, -31


@figure("p3-14-glucose-and-atp", size=(W, H), kind="energy-profile",
        alt="Three levels of the Gibbs energy. From glucose, phosphate and ATP a brown arrow goes up by 12 kilojoules per mole: the sugar has its phosphate. Then a blue arrow goes down by 31: ATP has become ADP. The sum is an arrow down by 19.")
def sugar(c):
    page(c, W, H)

    def y(g):
        return 4.3 + 0.165 * g

    total = SUGAR + ATP
    c.arrow((0.35, 0.4), (0.35, 6.9), width=0.9)
    c.text((0.5, 6.95), r"$G'^\circ$", pos="right")
    level(c, 1.0, 3.9, y(0))
    words(c, (2.4, y(0) - 0.55), ["glucose, phosphate", "and ATP"], gap=0.38)
    level(c, 3.7, 7.4, y(SUGAR))
    words(c, (5.6, y(SUGAR) + 0.3), "the sugar has its phosphate")
    level(c, 7.2, 11.6, y(total))
    words(c, (9.6, y(total) - 0.32), "glucose 6-phosphate and ADP")
    level(c, 3.9, 10.6, y(0), dash="dotted", colour="muted")
    step(c, 3.8, y(0), y(SUGAR), UP)
    step(c, 7.3, y(SUGAR), y(total), PAY)
    step(c, 10.2, y(0), y(total), GIBBS, 1.8)
    words(c, (3.7, 5.4), f"$+{SUGAR}$ kJ/mol", pos="left", colour=UP)
    words(c, (7.2, 3.3), ["ATP pays", f"$-{-ATP}$ kJ/mol"], pos="left", colour=PAY)
    words(c, (10.1, 2.9), ["the sum", f"$-{-total}$ kJ/mol"], pos="left", colour=GIBBS)
