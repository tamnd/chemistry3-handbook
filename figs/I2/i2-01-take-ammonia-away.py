"""I2, Chapter 1, fig:wer-take-away. The row of platinum with four hands: each step takes out one ammonia and puts in one chloride."""

from _i2_01 import page, tex, tint
from _i2_complex import brackets, centre, hashed, places, plain, wedge

from chb.figlib import FULL, figure

COLOURS = "real"
ORDER = (0, 1, 3, 5, 2, 4)                       # the places that chloride takes, one after the other
CHARGE = ("4+", "3+", "2+", "+", "0", "-", "2-")


@figure("i2-01-take-ammonia-away", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Seven brackets in two rows, each with a platinum and six neighbours. The first has six N, and in each step one N becomes Cl. The "
            "charges are 4+, 3+, 2+, 1+, no charge, 1- and 2-. Under each stands its formula.")
def take_ammonia_away(c):
    page(c, FULL, 3.1)
    spots = [(1.55 + 3.45 * k, 6.05) for k in range(4)] + [(3.3 + 3.45 * k, 2.05) for k in range(3)]
    for n, (x, y) in enumerate(spots):
        kinds = ["N"] * 6
        for place in ORDER[:n]:
            kinds[place] = "Cl"
        assert kinds.count("N") == 6 - n and CHARGE[n] == {0: "0", 1: "+", -1: "-"}.get(4 - n, f"{abs(4 - n)}{'+' if n < 4 else '-'}")
        at, o = places(x, y, 0.88), (x, y)
        for k in (4, 5, 0, 1, 2, 3):
            hue = "#2563EB" if kinds[k] == "N" else "#15803D"
            (hashed if k > 3 else plain if k < 2 else wedge)(c, o, at[k], 0.27, 0.27)
            c.circle(at[k], 0.27, fill=tint(hue, 0.76), color=hue, width=1.0)
            c.label(at[k], rf"\mathrm{{{kinds[k]}}}", pos="center", size="footnotesize", tick=True, gap=0)
            if k == 1:
                centre(c, o, "Pt", 0.28)
        brackets(c, x, y, "" if n == 4 else CHARGE[n], w=1.15, h=1.25, arm=0.14)
        a, b = 6 - n, n
        words = "[Pt" + (f"Cl{b if b > 1 else ''}" if b else "") + ("(NH3)" + (str(a) if a > 1 else "") if a else "") + "]"
        c.label((x, y - 1.62), tex(words, "" if n == 4 else CHARGE[n]), pos="center", gap=0)
        if n not in (3, 6):
            c.arrow((x + 1.5, y), (x + 1.98, y), color="muted", width=1.2)
