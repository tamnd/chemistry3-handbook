"""O3, Chapter 2: data lab strain table."""

from _o3_02 import CHAINS, RING_NAMES, RINGS
from _o3_02_draw import FULL, page, GREY, OUT, tint, words, figure


@figure("o3-02-data-lab-strain-table", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A table to fill in. The open chains: ethane, no CH2 group, minus 84.0; butane, two, minus 125.6; octane, six, "
            "minus 208.4. The rings: cyclopropane 53.3, cyclopentane minus 76.4, cyclohexane minus 123.1, cyclooctane minus "
            "126.1. For cyclobutane and cycloheptane the place of the gas is empty, and the heats of the liquid and of the "
            "vaporization stand beside it. The columns for the strain are empty.")
def data_lab_strain_table(c):
    page(c, FULL, 3.2)
    COL = [0.3, 3.35, 4.9, 6.9, 9.1, 11.3, 13.16]
    def row(y, cells, colour="ink"):
        words(c, COL[0] + 0.15, y, cells[0], colour, pos="right")
        for i, t in enumerate(cells[1:]):
            if t:
                words(c, COL[i + 2] - 0.2, y, t, colour, pos="left")
    minus = lambda v: f"{v:.1f}".replace("-", "$-$")
    y = 7.55
    row(y, ["", "", "liquid", "vaporization", "gas", ""], "mutedtext")
    words(c, 0.45, y, "molecule", "mutedtext", pos="right")
    words(c, COL[2] - 0.2, y, "$\\mathrm{CH_2}$", "mutedtext", pos="left")
    words(c, 12.34, y + 0.24, "strain", "mutedtext")
    words(c, 11.89, y - 0.18, "in all", "mutedtext")
    words(c, 12.79, y - 0.18, "for one", "mutedtext")
    c.segment((0.3, y - 0.45), (13.16, y - 0.45), color="ink", width=0.9)
    for k, (n, name) in enumerate((("0", "ethane"), ("2", "butane"), ("6", "octane"))):
        row(y - 0.85 - 0.62 * k, [name, n, "", "", minus(CHAINS[name][1])])
    top = y - 0.85 - 3 * 0.62
    c.segment((0.3, top + 0.31), (13.16, top + 0.31), color=GREY, width=0.7)
    wet = {4: ("3.0 to 3.1", "23.2 to 23.9"), 7: ("$-$156.4", "38.5")}
    for k, n in enumerate(range(3, 9)):
        h = top - 0.08 - 0.7 * k
        a, b = wet.get(n, ("", ""))
        row(h, [RING_NAMES[n], str(n), a, b, "" if n in wet else minus(RINGS[n])])
        if n in wet:
            c.rounded_rect(COL[3] + 2.45, h - 0.24, COL[4] + 2.05, h + 0.24, 0.06, fill=tint(OUT, 0.85), color=OUT, width=0.9)
        for u in (11.5, 12.4):
            c.rounded_rect(u, h - 0.24, u + 0.78, h + 0.24, 0.06, fill="white", color=GREY, width=0.7)
    c.segment((0.3, 0.72), (13.16, 0.72), color="ink", width=0.9)
    words(c, 0.45, 0.38, "Heats in kJ/mol at 298 K.", "mutedtext", pos="right")
