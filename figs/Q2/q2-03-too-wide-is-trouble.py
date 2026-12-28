"""Q2, Chapter 3, fig:bas-too-wide. Six atoms in a row with one bell each: tight ones and wide ones."""
from _q2_03 import FULL, HYBRID, INK, STRUT, WIDE, figure, lines, np, page


@figure("q2-03-too-wide-is-trouble", size=(FULL, 2.35), kind="drawing",
        alt="Two rows of six atoms with a bell curve on each. In the upper row the bells are narrow and hardly touch. In the lower row they are so wide that each one covers its neighbours and all look nearly the same.")
def wide(c):
    page(c, FULL, 2.35)
    x = np.linspace(0.3, 9.0, 300)
    for y, g, col, words in ((3.45, 2.8, HYBRID, ("tight functions:", "six different pieces")), (0.55, 0.12, WIDE, ("wide functions:", "each one is nearly", "a copy of the next"))):
        c.segment((0.3, y), (9.0, y), color="muted", width=0.8)
        for i in range(6):
            a = 1.4 + 1.3 * i
            c.curve([(u, y + 1.75 * np.exp(-g * (u - a) ** 2)) for u in x], color=col, width=1.2)
        for i in range(6):
            c.point((1.4 + 1.3 * i, y), color=INK, r=3)
        lines(c, 9.4, y + 1.25, *words, pos="right", color=col)
    c.text((9.4, 2.85), STRUT + "dots: the nuclei", pos="right", gap=0, color="muted")
