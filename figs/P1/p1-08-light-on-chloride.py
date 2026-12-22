"""P1, Chapter 8, fig:pul-light-on-chloride. Photons of four colours and the extra electron of a chloride ion."""

from _p1_08_take import TAKES

from chb.figlib import FULL, figure

COLOURS = "real"                       # the arrows have the colours of the light
HC = 1239.841984                       # eV nm, CODATA 2022
LIGHT = ((700, "red", "#C62828"), (580, "yellow", "#C98A00"), (400, "violet", "#6A3FA0"), (343, "ultraviolet", "#30343B"))
E = {nm: HC / nm for nm, _, _ in LIGHT}
assert [f"{E[nm]:.2f}" for nm in (700, 580, 400, 343)] == ["1.77", "2.14", "3.10", "3.61"]
assert E[343] > TAKES["Cl"] > HC / 344
DEPTH = TAKES["Cl"]


@figure("p1-08-light-on-chloride", size=(FULL, 2.7), kind="energy-profile",
        alt="A level for the extra electron of a chloride ion lies 3.61 electronvolts below a dashed line for the free "
            "electron. Four arrows start on the level. Red light, 700 nanometres, 1.77 electronvolts, yellow light and violet "
            "light, 400 nanometres, 3.10 electronvolts, end below the line. Ultraviolet light of 343 nanometres reaches it.")
def light(c):
    k = 1.2
    low = -k * DEPTH
    c.path([(0, 0), (11.4, 0)], color="muted", width=0.8, dash="dashed")
    c.text((0, 0), "the electron is free, and the chlorine atom is neutral", pos="above right", gap=3)
    c.segment((0, low), (11.4, low), width=2.0)
    c.label((0, low - 0.5), r"\text{the extra electron in }\mathrm{Cl}^{-}", pos="right", gap=0)
    for x, (nm, name, colour) in zip((1.0, 3.7, 6.4, 9.1), LIGHT, strict=True):
        c.arrow((x, low + 0.03), (x, low + k * min(E[nm], DEPTH)), color=colour, width=2.6)
        c.text((x + 0.1, low + 1.45), name, pos="right", gap=4, size="footnotesize")
        c.text((x + 0.1, low + 1.0), f"{nm} nm", pos="right", gap=4, size="footnotesize")
        c.text((x + 0.1, low + 0.55), f"{E[nm]:.2f} eV", pos="right", gap=4, size="footnotesize")
