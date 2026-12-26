"""O3, Chapter 4, fig:sup-vacuum. The price of a proton in water and in the gas, on one scale."""

from _o3_04 import GAS, GREY, UNIT, WATER, gas, page, pka, tint, words

from chb.figlib import FULL, figure

H = 2.9
ACIDS = ("hydrogen iodide", "acetic acid", "phenol", "methanol", "toluene")


@figure("o3-04-proton-in-a-vacuum", size=(FULL, H), kind="graph",
        alt="Bars on one scale from -100 to 1700 kJ/mol for five acids. In water: hydrogen iodide -59, acetic acid 27, phenol 57, methanol 88, toluene 234. In the gas: "
            "1315, 1457, 1462, 1597 and 1600.")
def bars(c):
    page(c, FULL, H)
    at = lambda v: 3.35 + 8.7 * v / 1650
    c.segment((at(-100), 0.95), (at(1650), 0.95), color="ink", width=0.9)
    for v in range(0, 1601, 400):
        c.segment((at(v), 0.95), (at(v), 0.83), color="ink", width=0.8)
        words(c, at(v), 0.57, f"${v}$", "mutedtext")
    words(c, at(1200), 0.2, "kJ/mol")
    c.segment((at(0), 0.95), (at(0), 6.55), color="ink", width=0.8)
    for k, name in enumerate(ACIDS):
        y = 6.0 - 1.1 * k
        for dy, v, ink in ((0.21, UNIT * pka(name), WATER), (-0.21, gas(name)[0], GAS)):
            c.polygon([(at(0), y + dy - 0.17), (at(v), y + dy - 0.17), (at(v), y + dy + 0.17), (at(0), y + dy + 0.17)], fill=tint(ink, 0.35), color=ink, width=0.7)
            words(c, at(max(v, 0)) + 0.12, y + dy, f"${v:.0f}$", ink, "right")
        words(c, at(-90), y, name, pos="left")
    words(c, at(230), 7.05, "in water", WATER, "right")
    words(c, at(1000), 7.05, "in the gas", GAS, "right")
    c.segment((at(-90), 6.75), (at(1650), 6.75), color=tint(GREY, 0.5), width=0.5)
