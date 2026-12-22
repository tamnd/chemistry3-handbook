"""P1, Chapter 8, fig:pul-relaxation-bill. Why the first electron of chlorine costs less than the rules make you expect."""

from _p1_08 import CLOUD, FIRST, LEFT, PULL, PUSH, RYDBERG, slater

from chb.figlib import FULL, figure, tint

Z = slater(17)[2]
FULL_PRICE = RYDBERG * Z ** 2 / 9
BACK_EACH = RYDBERG * ((Z + 0.35) ** 2 - Z ** 2) / 9
REST = FULL_PRICE - 6 * BACK_EACH
assert (round(FULL_PRICE), round(BACK_EACH, 1), round(REST), round(FIRST["Cl"])) == (56, 6.6, 16, 13)


@figure("p1-08-relaxation-bill", size=(FULL, 2.7), kind="graph",
        alt="Four columns in electronvolts. The first, 56, is the price when the other electrons sit still. From its top hang six "
            "blocks of 6.6 each, the energy that comes back when six electrons sink deeper. The third column, 16, is what is "
            "left. The fourth, 13, is the measured price of the first electron of chlorine.")
def bill(c):
    k = 4.7 / 60
    w = 1.5

    def column(x, a, b, colour, mix=0.45):
        c.polygon([(x, k * a), (x + w, k * a), (x + w, k * b), (x, k * b)], fill=tint(colour, mix), color=colour, width=0.8)

    column(0.6, 0, FULL_PRICE, PULL)
    c.text((0.6 + w / 2, k * FULL_PRICE), "56", pos="above", gap=3)
    for i in range(6):
        column(3.6, FULL_PRICE - (i + 1) * BACK_EACH, FULL_PRICE - i * BACK_EACH, CLOUD)
        c.text((3.6 + w / 2, k * (FULL_PRICE - (i + 0.5) * BACK_EACH)), "6.6", pos="center", size="footnotesize", gap=0)
    column(6.6, 0, REST, LEFT)
    c.text((6.6 + w / 2, k * REST), "16", pos="above", gap=3)
    column(9.6, 0, FIRST["Cl"], PUSH)
    c.text((9.6 + w / 2, k * FIRST["Cl"]), "13", pos="above", gap=3)
    c.path([(0.6 + w, k * FULL_PRICE), (3.6, k * FULL_PRICE)], color="muted", width=0.6, dash="dashed")
    c.path([(3.6 + w, k * REST), (6.6, k * REST)], color="muted", width=0.6, dash="dashed")
    c.segment((0.2, 0), (11.5, 0), width=0.9)
    for x, a, b in ((0.6, "the others", "sit still"), (3.6, "six sink", "deeper"), (6.6, "the bill", "by the rules"), (9.6, "measured", "")):
        c.text((x + w / 2, -0.12), a, pos="below", gap=0, size="footnotesize")
        if b:
            c.text((x + w / 2, -0.5), b, pos="below", gap=0, size="footnotesize")
    c.text((6.0, k * 52), "energy in eV", pos="right", color="muted")
