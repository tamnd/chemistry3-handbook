"""S13, Chapter 11, fig:fam-what-is-left-of-air. Take the oxygen out of 100 mL of air, then the nitrogen."""

from _s13 import page
from _s13_11 import GAS

from chb.figlib import FULL, figure, tint

N2, O2, AR = 78.084, 20.948, 0.934                 # the share of dry air by volume, in percent (noaa1976)
LEFT = (100.0, 100 - O2, 100 - O2 - N2)
assert [f"{v:.0f}" for v in LEFT] == ["100", "79", "1"] and f"{AR:.2f}" == "0.93"
WORDS = (("air", "100 mL"), ("no oxygen", "79 mL"), ("no nitrogen", "1 mL"))


@figure("s13-11-what-is-left-of-air", size=(FULL, 2.6), kind="drawing",
        alt="Three tall glasses stand upside down over water. The first holds 100 millilitres of air. An arrow with the words hot copper takes the oxygen "
            "leads to the second with 79 millilitres. An arrow with the words hot magnesium takes the nitrogen leads to the third. Only a small "
            "bubble of 1 millilitre is left at the top.")
def left(c):
    page(c, FULL, 2.6)
    for k, (v, (a, b)) in enumerate(zip(LEFT, WORDS, strict=True)):
        x, top, low = 1.9 + 4.9 * k, 5.6, 1.55
        h = (top - low) * v / 100
        c.path([(x - 1.35, 0.9), (x + 1.35, 0.9), (x + 1.35, 1.75), (x - 1.35, 1.75)], closed=True, color=None, fill=tint(GAS, 0.86))
        if h < top - low - 0.05:
            c.path([(x - 0.55, 1.7), (x + 0.55, 1.7), (x + 0.55, top - h), (x - 0.55, top - h)], closed=True, color=None, fill=tint(GAS, 0.86))
            c.segment((x - 0.55, top - h), (x + 0.55, top - h), color=GAS, width=0.9)
        c.path([(x - 0.55, 1.2), (x - 0.55, top), (x + 0.55, top), (x + 0.55, 1.2)], color="ink", width=1.2)
        c.path([(x - 1.35, 2.1), (x - 1.35, 0.9), (x + 1.35, 0.9), (x + 1.35, 2.1)], color="ink", width=1.0)
        c.text((x, 6.1), f"{b}", pos="center")
        c.text((x, 0.45), a, pos="center")
    for x, a, b in ((4.35, "hot copper", "takes oxygen"), (9.25, "hot magnesium", "takes nitrogen")):
        c.arrow((x - 0.95, 3.6), (x + 0.95, 3.6), color="ink", width=1.2)
        c.text((x, 4.15), a, pos="center", size="footnotesize")
        c.text((x, 3.15), b, pos="center", size="footnotesize")
    c.text((12.4, 5.55), "a bubble", pos="right", gap=0, size="footnotesize", color=GAS)
