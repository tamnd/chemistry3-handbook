"""P1, Chapter 7, fig:per-shell-of-8. Potassium and zinc: the third shell has 18 places, and only 8 are taken in potassium."""

from _p1_07 import boxes, hund, measured

from chb.figlib import FULL, figure
from chb.figlib import elements as el


def shells(s):
    out = {}
    for name, n in measured(s).items():
        out[name[0]] = out.get(name[0], 0) + n
    return [out[k] for k in sorted(out)]


@figure("p1-07-misconception-shell-of-8", size=(FULL, 1.9), kind="drawing",
        alt="Potassium: 3s and 3p are full, the five boxes of 3d are empty, and one electron sits in 4s. The shells hold 2, 8, 8 and 1. Zinc: "
            "3d is full with 10 electrons. The shells hold 2, 8, 18 and 2.")
def shell_of_8(c):
    for row, s in enumerate(("Zn", "K")):
        y, x = 1.75 * row, 1.6
        held = measured(s)
        c.label((0.7, y + 0.3), rf"_{{{el.element(s).number}}}\mathrm{{{s}}}", pos="left", gap=0)
        c.label((1.5, y + 0.3), r"[\mathrm{Ne}]", pos="left", gap=0)
        for name in ("3s", "3p", "3d", "4s"):
            n = held.get(name, 0)
            x = boxes(c, x, y, hund(name, n), name, u=0.56, mark=range(5) if name == "3d" and not n else ()) + (0.25 if name != "3d" else 0.6)
        c.text((x + 0.2, y + 0.3), "shells: " + ", ".join(map(str, shells(s))), pos="right")
    assert shells("K") == [2, 8, 8, 1] and shells("Zn") == [2, 8, 18, 2] and shells("Kr") == [2, 8, 18, 8]
    c.brace((1.6, 2.5), (6.9, 2.5), "shell 3: 18 places", math=False)
    c.view(-0.4, 12.6, -0.65, 3.5)
