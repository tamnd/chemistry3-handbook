"""O1, Chapter 7, fig:hil-check-read-three-numbers. A profile with an axis of energies: 0, 80 and -40 kJ/mol."""

from _o1_07 import page, way

from chb.figlib import WIDE, figure

LEVELS = (0, 80, -40)


@figure("o1-07-check-read-three-numbers", size=(WIDE, 2.4), kind="energy-profile",
        alt="A profile on an axis from minus 60 to 100 kilojoule per mole with a line at each 20. The start is at 0, the pass at 80 and the end at minus 40.")
def check(c):
    page(c, WIDE, 2.4)
    x0, k = 1.5, 0.029

    def y(e):
        return 0.75 + k * (e + 60)

    for e in range(-60, 101, 20):
        c.segment((x0, y(e)), (10.4, y(e)), color="light", width=0.5)
        c.label((x0, y(e)), str(e), pos="left", gap=3, size="footnotesize", tick=True)
    c.segment((x0, y(-60)), (x0, y(100)), color="ink", width=0.6)
    way(c, (2.7, 5.9, 9.2), [y(e) for e in LEVELS], half=0.8, width=1.8)
    c.text((0.2, 5.75), "energy (kJ/mol)", pos="right", gap=0)
    c.text((5.95, 0.4), "progress", pos="center")
