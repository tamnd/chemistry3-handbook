"""Q2, Chapter 6, fig:ens-output. The thermochemistry of water as a program prints it, with a note at each line."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, num, page, rect, words
from _q2_06_runs import climb, gas

H = 3.0
W = climb(gas("water-tzvp"))
LINES = (("Electronic energy", W["E"], "ink", "$E$, the end of the search"), ("Zero-point correction", W["zero"], SHAKE, "step one: the waves"),
         ("Thermal correction to energy", W["zero"] + W["heat"], TURN, "steps one and two"), ("Thermal correction to enthalpy", W["zero"] + W["heat"] + W["push"], FLY, "one, two and three: $+RT$"),
         ("Thermal correction to Gibbs energy", W["G"] - W["E"], HYBRID, "all four steps"), ("Electronic and thermal Gibbs energy", W["G"], "ink", "$G$, the end of the stairs"))


@figure("q2-06-output-with-names", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    rect(c, 0.2, 1.05, 8.9, 6.6, fill=GREY, k=0.95)
    for i, (s, v, color, note) in enumerate(LINES):
        y = 6.1 - 0.9 * i
        words(c, 0.4, y, s, pos="right", size=SMALL)
        words(c, 8.7, y, f"{v / num.KJ:.5f}".replace("-", "$-$"), pos="left", size=SMALL)
        c.segment((9.0, y), (9.35, y), color=color, width=1.2)
        words(c, 9.45, y, note, pos="right", size=SMALL, color=color)
    words(c, 6.73, 0.4, r"$E_\mathrm{h}$, water at 298.15 K and 1 bar, B3LYP-D4 and def2-TZVP; the words differ from program to program", size=SMALL, color=GREY)
