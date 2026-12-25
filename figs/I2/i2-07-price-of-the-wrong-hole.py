"""I2, Chapter 7, fig:hmp-preference. What six neighbours give more than four, for each number of d electrons."""

from _i2_07 import AIMS, BETWEEN, bar, frame, page, prefers, say
from chb.figlib import FULL, figure


@figure("i2-07-price-of-the-wrong-hole", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Bars for 0 to 10 d electrons, the stabilization with six neighbours minus the one with four, in gaps of the octahedron: 0, 0.13, 0.27, 0.84, 0.42, 0, 0.13, 0.27, 0.84, 0.42, 0. Three and eight stand out.")
def price_of_the_wrong_hole(c):
    page(c, FULL, 2.65)
    g = frame(c, (-0.5, 10.5), (0, 1.0), (1.3, 1.65, 13.2, 6.0))
    g.axes("", "", xticks=(), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), over=0.0, grid=False)
    ions = {0: "Mg(II)", 3: "Cr(III)", 4: "Mn(III)", 5: "Fe(III)", 6: "Fe(II)", 7: "Co(II)", 8: "Ni(II)", 9: "Cu(II)", 10: "Zn(II)", 1: "Ti(III)", 2: "V(III)"}
    for n in range(11):
        x, y = g(n, prefers(n))
        if prefers(n) > 0:
            bar(c, x - 0.3, x + 0.3, 1.65, y, AIMS if prefers(n) > 0.8 else BETWEEN, 0.45)
        say(c, x, y + 0.28, f"{prefers(n):.2f}" if prefers(n) else "0", bold=prefers(n) > 0.8)
        say(c, x, 1.27, str(n))
        say(c, x, 0.7, ions[n], small=True, hue="muted")
    say(c, 0.1, 6.45, "six neighbours better than four, by so many gaps", pos="right", hue="muted")
    say(c, 1.0, 1.27, "d", pos="left", hue="muted")
