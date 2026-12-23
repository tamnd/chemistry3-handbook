"""P3, Chapter 3, fig:tab-bonds. Breaking costs and forming pays: hydrogen and oxygen to steam over free atoms, to scale."""

from _p3_03 import HEAT, STRUT, WORK, F, level, page, step, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
UP = 4 * 217.998 + 2 * 249.18                            # atoms of hydrogen and oxygen, cox1989
NET = 2 * F["H2O(g)"]


@figure("p3-03-misconception-bond-gives", size=(W, 3.2), aspect="auto", kind="graph",
        alt="Three levels to scale. Two hydrogen and one oxygen molecule at 0, the free atoms 1370 kJ higher, and two molecules of steam at minus 484. An arrow up is "
            "marked breaking costs, a longer one down forming pays 1854, and a short one the heat of the reaction, 484.")
def bonds(c):
    page(c, W, 3.2)
    assert round(UP) == 1370 and round(NET) == -484 and round(UP - NET) == 1854
    y = lambda h: 2.35 + 0.0034 * h
    level(c, 0.4, 5.2, y(0))
    words(c, 1.75, y(0) - 0.4, r"$2\,\mathrm{H_2} + \mathrm{O_2}$")
    level(c, 2.6, 9.6, y(UP))
    words(c, 6.1, y(UP) + 0.42, r"$4\,\mathrm{H} + 2\,\mathrm{O}$, free atoms")
    level(c, 4.2, 11.7, y(NET))
    words(c, 9.8, y(NET) - 0.4, r"$2\,\mathrm{H_2O(g)}$")
    step(c, 3.2, y(0), y(UP), "$+1370$", side="left", colour=WORK, width=2.2)
    words(c, 3.05, y(UP / 2) - 0.5, "breaking costs", WORK, pos="left")
    step(c, 8.6, y(UP), y(NET), "$-1854$", colour=HEAT, width=2.2)
    words(c, 8.72, y((UP + NET) / 2) - 0.5, "forming pays", HEAT, pos="right")
    step(c, 4.7, y(0), y(NET), "", colour=HEAT, width=1.6)
    c.text((4.85, y(NET / 2)), STRUT + "the heat, $-484$", color=HEAT, pos="right", gap=0)
    words(c, 11.7, 7.75, "in kJ, to scale", "mutedtext", pos="left")
