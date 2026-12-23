"""A2, Chapter 8, fig:cpl-karplus. The step against the angle, with the numbers of two sources."""

from _a2_08 import BIG, FULL, GREY, PROTON, STRUT, figure, karplus, page

X, Y = (lambda a: 1.5 + a * 9.4 / 180), (lambda j: 1.35 + j * 6.2 / 16)


@figure("a2-08-karplus-curve", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph of the step in hertz against the angle from 0 to 180 degrees. Two curves of the same form start high, fall to a low place near 90 degrees and rise "
            "to their highest value at 180. The upper one goes from 13 to 15 Hz, the lower one from 8.1 to 10.3. On the lower one 60 and 180 degrees are marked.")
def curves(c):
    page(c, FULL, 3.2)
    for j in range(0, 17, 4):
        c.segment((X(0), Y(j)), (X(180), Y(j)), color="#D1D5DB", width=0.5)
        c.label((X(0), Y(j)), str(j), pos="left", size="footnotesize", gap=4, tick=True)
    for a in range(0, 181, 30):
        c.tick((X(a), Y(0)), (0, 1), length=5)
        c.label((X(a), Y(0)), f"{a}°", pos="below", size="footnotesize", gap=3.4, tick=True)
    c.segment((X(0), Y(0)), (X(180), Y(0)), color="ink", width=0.7)
    c.segment((X(0), Y(0)), (X(0), Y(16.3)), color="ink", width=0.7)
    for numbers, ink, dash, words in (((12, -1, 2), GREY, "dashed", ("12, \u22121, 2", "ethane")), ((7.76, -1.10, 1.40), PROTON, "solid", ("7.76, \u22121.10, 1.40", "sugars"))):
        c.path([(X(a), Y(karplus(a, *numbers))) for a in range(0, 181, 3)], color=ink, width=1.8, dash=dash)
        for k, w in enumerate(words):
            c.text((X(180) + 0.2, Y(karplus(180, *numbers)) - 0.42 * k), STRUT + w, color=ink, pos="right", gap=0, size="small")
    for a, words, dx, dy in ((60, "2.8 Hz", -0.75, -0.4), (180, "10.3 Hz", -1.0, 0.05)):
        c.circle((X(a), Y(karplus(a))), 0.12, color=BIG, fill=BIG)
        c.text((X(a) + dx, Y(karplus(a)) + dy), STRUT + words, color=BIG)
    c.text((X(90), 0.2), STRUT + r"dihedral angle $\varphi$")
    c.text((0.1, Y(16.3) + 0.35), STRUT + "step $J$ in Hz", pos="right", gap=0)
