"""I2, Chapter 6, fig:spn-odd-rows. The moments of two salts at each temperature of the table: three points that do not fit."""

from _i2_06 import HUE, MAGNETS, MOMENTS, WRONG, frame, mark, page, say, spin_only
from chb.figlib import FULL, figure


@figure("i2-06-two-odd-rows", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A graph of the moment against temperature for two salts. Gadolinium ethyl sulfate: 7.55 at 15 kelvin, 4.16 at 20, 7.48 at 169 and 7.50 at 291. Nickel sulfate: 3.11, 3.19, then 3.68 at 77 and 3.67 at 170, and 3.29 at 292. The points that do "
            "not fit have a ring.")
def two_odd_rows(c):
    page(c, FULL, 2.4)
    g = frame(c, (0, 310), (0, 9), (1.1, 1.15, 9.3, 5.4))
    g.axes("", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 2, 4, 6, 8), over=0.2, grid=False)
    say(c, 5.2, 0.3, "temperature in K", hue="muted")
    say(c, 1.1, 5.85, "moment", pos="right", hue="muted")
    for salt, metal, odd, tex in (("Gd(C2H5SO4)3.9H2O", "Gd", (1,), r"\mathrm{Gd(C_2H_5SO_4)_3\cdot 9H_2O}"), ("NiSO4.7H2O", "Ni", (2, 3), r"\mathrm{NiSO_4\cdot 7H_2O}")):
        n = MAGNETS[salt][1]
        c.segment(g(0, spin_only(n)), g(310, spin_only(n)), color=HUE[metal], width=0.8, dash="dashed")
        for k, (row, m) in enumerate(zip(MAGNETS[salt][3], MOMENTS[salt], strict=True)):
            p = g(row[0], m)
            mark(c, p, metal, 0.11)
            if k in odd:
                c.circle(p, 0.26, color=WRONG, width=1.5)
                say(c, p[0] + 0.4, p[1] + 0.12, f"{m:.2f}", pos="right", small=True)
        c.label((9.55, g(0, spin_only(n))[1]), tex, pos="right", gap=0, color=HUE[metal])
        say(c, 9.55, g(0, spin_only(n))[1] - 0.5, f"spin only: {spin_only(n):.2f}", pos="right", small=True, hue="muted")
