"""P3, Chapter 14, fig:cou-check-atp. Three steps that go up and the step of ATP, for a question."""

from _p3_14 import FULL, PAY, UP, figure, page, step, words

W, H = 0.85 * FULL, 2.7
STEPS = (("A", 10), ("B", 24), ("C", 43), ("ATP", -31))


@figure("p3-14-check-atp", size=(W, H), kind="energy-profile",
        alt="Four arrows from one line. A goes up by 10, B by 24 and C by 43 kilojoules per mole. ATP goes down by 31.")
def check(c):
    page(c, W, H)

    def y(g):
        return 2.9 + 0.077 * g

    c.segment((0.9, y(0)), (11.0, y(0)), width=1.0)
    for k, (letter, g) in enumerate(STEPS):
        x = 1.8 + 2.6 * k
        colour = UP if g > 0 else PAY
        step(c, x, y(0), y(g), colour)
        c.text((x + 0.12, y(g / 2)), f"${g:+d}$", pos="right", color=colour)
        words(c, (x, y(0) + (-0.32 if g > 0 else 0.32)), letter)
    words(c, (0.2, 6.45), r"$\Delta G'^\circ$, kJ/mol", pos="right")
