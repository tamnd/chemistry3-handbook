"""P5, Chapter 13, fig:sky-lab-result. The last stops of three times twenty lights, thrown by a program, and what one expects."""

from _p5_13 import BITE, COOL, FULL, MARK, WARM, figure, page, say, says

H = 3.1
TEMPS = [288, 285, 279, 273, 265, 257, 248, 236, 221, 217, 217]       # the ground and the ten strips, K


@figure("p5-13-lab-brightness-against-layers", size=(FULL, H), kind="graph",
        alt="Three columns of dots over one scale of eleven floors, each dot one light. Caught badly: the twenty dots are spread over all floors, mean 238 kelvin. Caught well: 13 in the top strip, 5 in the next, 2 below, mean 217. Twice the gas: most are in the four upper strips, two in the fifth, mean 221. Grey lines show the expected numbers.")
def draw(c):
    page(c, FULL, H)
    y = lambda k: 1.05 + 0.5 * k                                      # noqa: E731
    for k, T in enumerate(TEMPS):
        say(c, 1.55, y(k), "ground, 288" if k == 0 else f"{T}", pos="left", size="footnotesize")
    say(c, 0.2, 6.75, "strip, K", size="footnotesize", color="mutedtext")
    d = 0.185
    for i, (name, n, p, colour, mean) in enumerate((("caught badly", [2, 1, 0, 1, 0, 1, 1, 3, 4, 4, 3], 1 / 6, WARM, 237.5), ("caught well", [0] * 8 + [2, 5, 13], 5 / 6, COOL, 217.4), ("twice the gas", [0, 0, 0, 0, 0, 2, 0, 0, 2, 3, 13], 1 / 3, BITE, 221.4))):
        assert sum(n) == 20 and abs(sum(a * b for a, b in zip(n, TEMPS, strict=True)) / 20 - mean) < 0.06, sum(a * b for a, b in zip(n, TEMPS, strict=True)) / 20
        x = 1.8 + 3.95 * i
        c.segment((x, 0.8), (x, 6.35), width=0.8)
        for k, m in enumerate(n):
            want = 20 * (1 - p) ** 10 if k == 0 else 20 * p * (1 - p) ** (10 - k)
            if want > 0.05:
                c.segment((x, y(k) - 0.14), (x + d * want, y(k) - 0.14), color="muted", width=2.2)
            for j in range(m):
                c.circle((x + 0.12 + d * j, y(k) + 0.04), 0.075, color=colour, width=0.5, fill=colour, layer=MARK)
        say(c, x + 0.1, 6.75, name, color=colour)
        say(c, x + 3.55, y(3), f"{mean + 0.001:.0f} K", pos="left", color=colour, size="normalsize")
    says(c, 13.2, 0.35, "computed with a die in a program, grey: expected")
