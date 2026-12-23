"""Q1, Chapter 13, fig:scf-check-stop. The rounds for HeH+ as a table, for a question."""
from _q1_13 import BACK, HEH, PATH, R, at_first, energy, num, page

from chb.figlib import figure


@figure("q1-13-check-stop", size=(5.0, 1.75), kind="drawing",
        alt="A table with the rounds two to six. The energy with the nuclei is minus 2.7750, minus 2.8596, minus 2.8607, minus 2.8607, minus 2.8607 hartree. "
            "The number of electrons at the helium is 1.8438, 1.5671, 1.5326, 1.5299, 1.5297.")
def table(c):
    page(c, 5.0, 1.75)
    e = [energy(HEH, p) + 2 / R for p in PATH[:5]]
    n = [at_first(HEH, p) for p in PATH[:5]]
    assert [round(x, 4) for x in e] == [-2.7750, -2.8596, -2.8607, -2.8607, -2.8607]
    assert [round(x, 4) for x in n] == [1.8438, 1.5671, 1.5326, 1.5299, 1.5297]
    c.polygon([(0.15, 3.1), (12.55, 3.1), (12.55, 4.2), (0.15, 4.2)], color=None, fill="muted!12", layer=BACK)
    for y in (4.2, 3.1, 1.7, 0.3):
        c.segment((0.15, y), (12.55, y), color="muted", width=0.8 if y in (4.2, 0.3) else 0.5)
    c.text((0.4, 3.65), "round", pos="right", gap=0)
    c.text((0.4, 2.4), r"energy, in $E_\mathrm{h}$", pos="right", gap=0)
    c.text((0.4, 1.0), "electrons at the helium", pos="right", gap=0)
    for i in range(5):
        x = 5.4 + 1.55 * i
        c.text((x, 3.65), str(i + 2))
        c.label((x, 2.4), num(e[i]), pos="center")
        c.label((x, 1.0), num(n[i]), pos="center")
