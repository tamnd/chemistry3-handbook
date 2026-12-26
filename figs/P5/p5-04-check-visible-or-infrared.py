"""P5, Chapter 4, fig:shk-check-visible. Four bonds: the first step, the shrinking, and how many steps the light brings."""

from _p5_04 import FULL, GREY, SHAKE, figure, line, page, say, says

H = 2.9
BONDS = (("A", 3500, 100, 5), ("B", 1730, 20, 4), ("C", 2886, 104, 6), ("D", 2900, 120, 3))      # first step and shrinking in 1/cm


@figure("p5-04-check-visible-or-infrared", size=(FULL, H), kind="drawing",
        alt="Four ladders. A: first step 3500, each next one 100 shorter, an arrow over 5 steps. B: first step 1730, each next one 20 shorter, 4 steps. C: first step 2886, each next one 104 shorter, 6 steps. D: first step 2900, each next one 120 shorter, 3 steps.")
def draw(c):
    page(c, FULL, H)
    for k, (name, first, less, n) in enumerate(BONDS):
        x = 0.9 + 3.3 * k
        y = [1.95 + 4.55 * line(first + less, less / 2, v) / 17000 for v in range(n + 1)]
        for v, h in enumerate(y):
            c.segment((x, h), (x + 1.3, h), width=1.2)
            say(c, x - 0.12, h, str(v), pos="left", color=GREY)
        c.arrow((x + 0.65, y[0]), (x + 0.65, y[-1]), color=SHAKE, width=1.8, dash="dashed")
        say(c, x + 0.65, y[-1] + 0.4, name, pos="center", size="normalsize")
        say(c, x + 0.65, 1.5, f"first step {first}", pos="center")
        say(c, x + 0.65, 1.05, f"then {less} less", pos="center")
        say(c, x + 0.65, 0.6, "each time", pos="center")
    says(c, 13.3, 0.12, "invented and rounded, in cm⁻¹")
