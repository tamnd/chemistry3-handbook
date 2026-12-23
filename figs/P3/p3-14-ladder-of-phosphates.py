"""P3, Chapter 14, fig:cou-ladder-of-phosphates. Four carriers of a phosphate group and the free group in water."""

from _p3_14 import FULL, GIBBS, GREY, PAY, STRUT, UP, bow, figure, page, words

W, H = 0.9 * FULL, 3.1
RUNGS = (("PEP", 60, "#86198F"), ("ATP", 31, PAY), ("diphosphate", 24, GREY), ("sugar phosphate", 12, UP))


@figure("p3-14-ladder-of-phosphates", size=(W, H), kind="energy-profile",
        alt="A ladder with four rungs over a ground line, which is the free phosphate in water. The heights in kilojoules per mole are 60 for PEP, 31 for ATP, 24 for diphosphate and 12 for the sugar phosphate. Curved arrows show the group handed down from PEP to ATP and from ATP to the sugar.")
def ladder(c):
    page(c, W, H)

    def y(g):
        return 0.95 + 0.092 * g

    c.arrow((1.0, 0.95), (1.0, 7.45), width=0.9)
    for g in range(0, 61, 20):
        c.segment((0.92, y(g)), (1.08, y(g)), width=0.8)
        c.text((0.85, y(g)), str(g), pos="left", size="footnotesize")
    c.text((1.2, 7.4), "kJ/mol given off", pos="right")
    c.segment((1.0, y(0)), (11.9, y(0)), width=1.2)
    words(c, (6.4, 0.5), "free phosphate in water")
    for k, (name, g, colour) in enumerate(RUNGS):
        x = 1.9 + 2.55 * k
        c.segment((x, y(g)), (x + 1.8, y(g)), color=colour, width=2.4)
        words(c, (x + 0.9, y(g) + 0.32), name, colour=colour)
        c.arrow((x + 0.4, y(g)), (x + 0.4, y(0) + 0.03), color=colour, width=1.0, dash="dashed")
        c.text((x + 0.5, (y(g) + y(0)) / 2), STRUT + f"${g}$", pos="right", color=colour)
    bow(c, [(3.8, y(60)), (4.7, y(53)), (5.2, y(38))], GIBBS, 1.4)
    words(c, (5.1, y(53)), "PEP can load ATP", pos="right", colour=GIBBS, size="footnotesize")
    bow(c, [(6.3, y(33) + 0.1), (8.2, y(40)), (10.2, y(32)), (10.5, y(18))], GIBBS, 1.4)
    words(c, (8.6, y(43)), "ATP can load the sugar", pos="right", colour=GIBBS, size="footnotesize")
