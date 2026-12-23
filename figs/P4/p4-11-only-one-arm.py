"""P4, Chapter 11, fig:hel-only-one-arm. Three shapes of the rate against the pH, with invented constants."""

from _p4_11 import FULL, NEW, frame, lines, math, page

from chb.figlib import figure

LG = math.log10
SHAPES = (("one arm", "only acid helps", lambda x: 0.6 - 0.72 * x),
          ("a floor and one arm", "by itself or with acid", lambda x: LG(10 ** (0.6 - x) + 10 ** -3.4)),
          ("a hill", "many enzymes", lambda x: 0.2 - LG(1 + 10 ** (5.5 - x) + 10 ** (x - 8.5))))


@figure("p4-11-only-one-arm", size=(FULL, 2.3), kind="graph",
        alt="Three small graphs of the rate, in powers of ten, against the pH. The first is a line that falls. The second falls and then stays flat. "
            "The third rises, is flat around pH 7, and falls: a hill.")
def shapes(c):
    page(c, FULL, 2.3)
    for i, (name, words, law) in enumerate(SHAPES):
        x = 0.75 + 4.45 * i
        f = frame(c, (0, 14), (-6, 1), (x, 1.0, x + 3.5, 4.4))
        f.axes("\\mathrm{pH}", "k'" if i == 0 else "", "", "", xticks=(0, 7, 14), yticks=(), over=0.25)
        f.curve(law, 0 if i < 2 else 1.0, 8.9 if i == 0 else 14 if i == 1 else 13.2, color=NEW, n=300)
        lines(c, x + 1.75, 5.5, name, pos="center")
        c.text((x + 1.75, 5.05), words, pos="center", color="muted")
