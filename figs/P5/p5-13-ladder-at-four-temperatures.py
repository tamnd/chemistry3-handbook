"""P5, Chapter 13, fig:sky-four-ladders. One hundred molecules of carbon monoxide on their levels at four temperatures."""

from _p5_13 import COOL, FULL, LEVEL, WARM, crowd, figure, page, say, says

H = 3.1


@figure("p5-13-ladder-at-four-temperatures", size=(FULL, H), kind="graph",
        alt="Four ladders with the levels J 0 to 6. A dot is one of one hundred molecules. At 10 kelvin 25, 44, 24, 6 and 1 stand on the lowest five. At 20 kelvin the most are on J 1 and 2. At 50 kelvin they reach J 6. At 300 kelvin only 36 are in the picture, and 64 stand higher.")
def draw(c):
    page(c, FULL, H)
    y = lambda j: 1.05 + 0.82 * j                                     # noqa: E731
    say(c, 0.2, 7.0, "level", size="footnotesize", color="mutedtext")
    for j in range(7):
        say(c, 0.2, y(j) + 0.1, f"$J={j}$", size="footnotesize")
        say(c, 1.2, y(j) + 0.1, f"{LEVEL[j]:.0f} K", size="footnotesize", color="mutedtext")
    for k, T in enumerate((10, 20, 50, 300)):
        x = 2.1 + 2.8 * k
        n = [round(v) for v in crowd(T)]
        for j, m in enumerate(n):
            c.segment((x, y(j)), (x + 2.05, y(j)), color="muted", width=0.9)
            for i in range(m):
                c.circle((x + 0.07 + 0.112 * (i % 18), y(j) + 0.09 + 0.125 * (i // 18)), 0.046, color=None, fill=COOL)
            if m:
                say(c, x + 2.12, y(j) + 0.1, f"{m}", size="footnotesize")
        say(c, x + 1.0, 7.0, f"{T} K", pos="center")
        rest = 100 - round(sum(crowd(T)))
        if rest > 1:
            say(c, x + 1.0, y(6) + 0.62, f"{rest} stand higher", pos="center", size="footnotesize", color=WARM)
    says(c, 13.2, 0.4, "calculated from the places of the lines")
