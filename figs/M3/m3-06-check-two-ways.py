"""M3, Chapter 6, fig:jnc-check-two-ways. Four invented lamps; one of them cannot be right. The figure does not tell which."""

from _m3_06 import ANTI, FULL, MARK, figure, note, page, pl, say

LAMPS = {"A": (1.9, 1.72), "B": (2.2, 1.98), "C": (2.5, 1.70), "D": (2.75, 2.57)}
assert round(LAMPS["C"][0] - LAMPS["C"][1], 1) == 0.8


@figure("m3-06-check-two-ways", size=(FULL, 3.0), kind="graph",
        alt="The voltage of the first glow against the photon energy. A line has the slope 1 and lies 0.2 volt too low. Four open rings: A at 1.9 electronvolts and 1.72 volts, B at 2.2 and 1.98, "
            "C at 2.5 and 1.70, D at 2.75 and 2.57.")
def four(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (1.6, 3.0), (1.4, 2.8), box=(1.6, 1.5, 12.0, 6.6))
    f.axes(x="", y="", xticks=[1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0], xticklabels=["1.6", "1.8", "2.0", "2.2", "2.4", "2.6", "2.8", "3.0"], yticks=[1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8],
           yticklabels=["1.4", "1.6", "1.8", "2.0", "2.2", "2.4", "2.6", "2.8"])
    c.path([tuple(f(1.62, 1.42)), tuple(f(2.98, 2.78))], color="ink", width=1.3)
    for name, (x, u) in LAMPS.items():
        p = f(x, u)
        c.circle(p, 0.13, color=ANTI, width=1.6, fill="white", layer=MARK)
        say(c, p[0] + 0.35, p[1] - 0.2, name, pos="right")
    say(c, 6.8, 0.45, "energy of one photon / eV")
    say(c, 0.3, 7.2, "voltage of the first glow / V", pos="right")
    note(c, 12.6, 7.2, "invented lamps")
