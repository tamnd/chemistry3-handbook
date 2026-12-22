"""F1, Chapter 3, fig:bal-electron-count. Ten electrons go from five peroxides to two permanganate ions."""

from _f1_03 import GREEN, PURPLE, SHAPES, check

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
check(("MnO4^-", "H^+", "e-", "Mn^2+", "H2O"), (-1, -8, -5, 1, 4), ("Mn", "O", "H", "q"))
check(("H2O2", "O2", "H^+", "e-"), (-1, 1, 2, 2), ("O", "H", "q"))
check(("MnO4^-", "H2O2", "H^+", "Mn^2+", "O2", "H2O"), (-2, -5, -6, 2, 5, 8), ("Mn", "O", "H", "q"))


@figure("f1-03-electron-count", size=(FULL, 2.2), kind="particles",
        alt="Five peroxide molecules in a row on top, each with two electrons below it, ten in all. Under the ten electrons stand two permanganate ions, "
            "and each takes a group of five electrons.")
def electron_count(c):
    c.text((-0.3, 5.0), "five peroxides give", pos="left", gap=0)
    c.text((-0.3, 3.0), "ten electrons", pos="left", gap=0)
    c.text((-0.3, 0.7), "two permanganates take", pos="left", gap=0)
    xs = []
    for i in range(5):
        x = 1.4 + 2.7 * i
        ch.molecule(c, (x, 5.0), "H2O2", r=0.5, shapes=SHAPES)
        for s in (-1, 1):
            xs.append(x + 0.675 * s)
            c.segment((x + 0.3 * s, 4.3), (x + 0.6 * s, 3.45), color="muted", width=0.8)
    for x in xs:
        c.circle((x, 3.0), 0.36, fill=tint(GREEN, 0.75), color=GREEN, width=1.0)
        c.label((x, 3.0), r"\mathrm{e^-}", pos="center", size="footnotesize")
    for k in (0, 1):
        five = xs[5 * k: 5 * k + 5]
        assert len(five) == 5
        mid = sum(five) / 5
        for x in five:
            c.segment((x, 2.6), (mid + 0.35 * (x - mid), 1.35), color="muted", width=0.8)
        c.rounded_rect(mid - 1.3, 0.1, mid + 1.3, 1.3, 0.2, color=PURPLE, fill=tint(PURPLE, 0.75), width=1.1)
        c.label((mid, 0.7), r"\mathrm{MnO_4^-}", pos="center")
    c.view(-6.2, 14.2, -0.1, 6.15)
