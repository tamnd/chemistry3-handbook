"""S14, Chapter 3, fig:brg-problem-turned-crystal. The peaks of three students, one with a wrong zero of the table."""

from _s14_03 import FLUORIDE, SALT, STRUT, bragg, curve, page, ph

from chb.figlib import FULL, figure

STUDENTS = (("A", SALT, 0.0, ("11.2", "23.0", "35.8")), ("B", SALT, 2.0, ("13.2", "25.0", "37.8")), ("C", FLUORIDE, 0.0, ("13.7", "28.3", "45.4")))


@figure("s14-03-problem-turned-crystal", size=(FULL, 3.3), kind="graph",
        alt="Three curves over the angle, each with three peaks. Student A has 11.2, 23.0 and 35.8 degrees, student B 13.2, 25.0 and 37.8, student C 13.7, 28.3 and 45.4.")
def turned_crystal(c):
    page(c, FULL, 3.3)
    for k, (name, edge, off, words) in enumerate(STUDENTS):
        y = 5.95 - 2.35 * k
        f = ph.Frame(c, (0, 50), (0, 130), box=(1.1, y, 12.8, y + 1.7))
        f.axes("", "", xticks=range(0, 51, 10), xticklabels=[f"{t}°" if k == 2 else "" for t in range(0, 51, 10)], yticks=(), over=(0.25, 0.15), grid=False)
        got = [float(f"{bragg(edge / 2, n):.1f}") + off for n in (1, 2, 3)]
        assert [f"{a:.1f}" for a in got] == list(words), got
        curve(c, f, list(zip(got, (100, 40, 20))), wide=0.22)
        for a, h in zip(got, (100, 40, 20)):
            c.label(f(a, h + 4), rf"{a:.1f}°", pos="above", gap=1)
        c.text((0.55, y + 0.9), STRUT + name, size="large")
    c.text((6.9, 0.35), STRUT + "angle on the table")
