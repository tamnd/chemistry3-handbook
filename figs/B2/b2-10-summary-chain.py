"""B2, Chapter 10, fig:rsp-summary. The whole chapter in one picture."""

from _b2_10 import ELECTRON, FALLS, LIFTED, OXYGEN, PROTON, Q, SMALL, WATER, WORTH, bend, cyt, machine, mol, page, proton, say, tray, two, wall, water
from chb.figlib import FULL, figure

H = 3.2


@figure("b2-10-summary-chain", size=(FULL, H), kind="drawing",
        alt="A wall with outside above and inside below. Complex I, III and IV stand in it, and blue arrows lead from NADH over them and over the "
            "two swimming carriers, Q in the oil and cytochrome c on the outer face, to oxygen, which becomes water. Four, four and two orange "
            "hydrogen ions stand outside above the three machines. Below, a line gives the three falls: 0.39, 0.18 and 0.57 volts.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 3.5, 4.6)
    xs = {"I": 1.9, "III": 6.6, "IV": 11.2}
    for k, x in xs.items():
        machine(c, x - 0.75, 3.05, x + 0.75, 5.0, k)
        c.arrow((x - 0.45, 5.08), (x - 0.45, 5.85), color=PROTON, width=1.5)
        n = LIFTED[k]
        for j in range(n):
            proton(c, x - 0.45 + 0.42 * (j - (n - 1) / 2), 6.15, 0.17)
        say(c, x - 0.45, 6.65, rf"{n} $\mathrm{{H^+}}$ outside", color=PROTON)
        say(c, x, 1.35, f"{FALLS[k]:.2f} V", color=ELECTRON)
        say(c, x, 0.85, f"{WORTH[k]:.0f} kJ/mol", size=SMALL)
    tray(c, 0.95, 2.1, True, False, 0.32, "")
    say(c, 1.45, 2.1, "NADH", "right")
    c.arrow((0.95, 2.48), (1.4, 3.0), color=ELECTRON, width=1.6)
    tray(c, 4.25, 4.05, True, True, 0.34, "")
    say(c, 4.25, 5.0, "Q in the oil")
    c.arrow((2.7, 4.05), (3.8, 4.05), color=ELECTRON, width=1.6)
    c.arrow((4.7, 4.05), (5.8, 4.05), color=ELECTRON, width=1.6)
    cyt(c, 8.9, 5.05, True, 0.34)
    say(c, 8.9, 5.65, r"cyt.\ \textit{c}")
    bend(c, (7.4, 4.75), (8.5, 5.0), 0.1, ELECTRON, 1.6)
    bend(c, (9.3, 5.0), (10.4, 4.7), 0.1, ELECTRON, 1.6)
    two(c, 10.3, 2.25, 0.2, False)
    c.arrow((10.5, 2.5), (10.85, 3.0), color=OXYGEN, width=1.4)
    c.arrow((11.55, 3.0), (11.75, 2.5), color=WATER, width=1.4)
    water(c, 11.9, 2.25, 0.2, False)
    say(c, 9.55, 2.25, r"$\mathrm{O_2}$", "left")
    say(c, 12.3, 2.25, "water", "right")
    say(c, 0.25, 7.25, "outside", "right", "mutedtext")
    say(c, 5.0, 2.3, "inside", "right", "mutedtext")
    say(c, 7.0, 7.45, r"ten $\mathrm{H^+}$ for each NADH", color=PROTON)
    say(c, 0.25, 0.35, "the falls of two electrons, standard values at pH 7", "right", "mutedtext", SMALL)
