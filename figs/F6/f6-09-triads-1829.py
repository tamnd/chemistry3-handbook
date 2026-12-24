"""F6, Chapter 9, fig:crd-triads. Four triads of 1829: the outer two at the ends of a line, their mean as a square and the measured middle as a dot.

The numbers are as printed in 1829 (dobereiner1829), with oxygen as 100."""

from _f6_09 import FULL, GREY, SOURCE, dot, figure, page, say

TRIADS = (("lithia", 195.310, "soda", 390.897, "potash", 589.916), ("lime", 356.019, "strontia", 647.285, "baryta", 956.880),
          ("sulfur", 32.239, "selenium", 79.263, "tellurium", 129.243), ("chlorine", 35.470, "bromine", 78.383, "iodine", 126.470))
A, B = 2.6, 10.9
OFF = [100 * (m / ((a + b) / 2) - 1) for _, a, _, m, _, b in TRIADS]


@figure("f6-09-triads-1829", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four lines, one for each family, with a square in the middle for the mean and a blue dot for the element in the middle. Lithia, soda, potash: 0.4 percent lighter than the "
            "mean. Lime, strontia, baryta: 1.4 percent. Sulfur, selenium, tellurium: 1.8 percent. Chlorine, bromine, iodine: 3.2 percent, and here the dot is far to the left of the square.")
def triads(c):
    page(c, FULL, 2.6)
    for k, ((left, a, mid, m, right, b), off) in enumerate(zip(TRIADS, OFF, strict=True)):
        y = 5.65 - 1.6 * k
        c.segment((A, y), (B, y), color=GREY, width=1.2)
        for x, words, number, side in ((A, left, a, "left"), (B, right, b, "right")):
            c.segment((x, y - 0.13), (x, y + 0.13), color=GREY, width=1.2)
            say(c, x + (-0.15 if side == "left" else 0.15), y + 0.2, [words, f"{number:.3f}"], pos=side)
        dot(c, (A + B) / 2, y, "computed", r=0.1)
        x = A + (B - A) * (m - a) / (b - a)
        dot(c, x, y, "source", r=0.1)
        say(c, x - 0.05, y + 0.36, f"{mid} {m:.3f}", color=SOURCE, pos="left")
        say(c, (A + B) / 2 + 0.05, y + 0.36, f"mean {(a + b) / 2:.3f}", pos="right")
        say(c, (A + B) / 2 + 0.05, y - 0.36, f"{-off:.1f} percent too light", pos="center", color=GREY)
