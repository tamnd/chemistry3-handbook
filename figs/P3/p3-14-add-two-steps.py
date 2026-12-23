"""P3, Chapter 14, fig:cou-add-two-steps. The ore splits, the carbon takes the oxygen, and the sum is a short way down."""

from _p3_14 import FULL, GIBBS, PAY, SUM, UP, figure, gibbs, level, page, step, words

W, H = 0.9 * FULL, 2.9
ORE, COAL = -gibbs("SnO2", 1000), gibbs("CO", 1000)


@figure("p3-14-add-two-steps", size=(W, H), kind="energy-profile",
        alt="Three levels of the Gibbs energy at 1000 K. From tin ore and carbon a long arrow goes up by 367.3 kilojoules per mole to tin, oxygen and carbon. "
            "From there a longer arrow goes down by 399.8 to tin and carbon monoxide. The end lies 32.5 below the start.")
def add_two_steps(c):
    page(c, W, H)
    k = 0.0138

    def y(g):
        return 1.15 + k * g

    end = ORE + COAL
    c.arrow((0.35, 0.4), (0.35, 6.9), width=0.9)
    c.text((0.5, 6.95), "$G^\\circ$ at 1000 K", pos="right")
    level(c, 1.0, 8.3, y(0), dash="dotted", colour="muted")
    level(c, 1.0, 4.0, y(0))
    words(c, (2.4, y(0) + 0.3), r"$\ce{SnO2 + 2C}$")
    level(c, 4.3, 7.7, y(ORE))
    words(c, (6.0, y(ORE) + 0.32), r"$\ce{Sn + O2 + 2C}$")
    level(c, 8.0, 11.6, y(end))
    words(c, (10.0, y(end) - 0.32), r"$\ce{Sn + 2CO}$")
    step(c, 4.15, y(0), y(ORE), UP)
    step(c, 7.85, y(ORE), y(end), PAY)
    words(c, (4.0, 3.9), ["the ore splits", f"$+{ORE:.1f}$ kJ/mol"], pos="left", colour=UP)
    words(c, (8.0, 3.9), ["carbon takes the oxygen", f"$-{-COAL:.1f}$ kJ/mol"], pos="right", colour=PAY)
    step(c, 9.0, y(0), y(end), SUM, 1.8)
    level(c, 8.3, 9.3, y(0), dash="dotted", colour="muted")
    words(c, (9.3, 1.3), f"the sum: $-{-end:.1f}$", pos="right", colour=GIBBS)
