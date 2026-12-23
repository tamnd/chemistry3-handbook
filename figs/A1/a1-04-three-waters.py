"""A1, Chapter 4, fig:spc-three-waters. The sums of the plus and the minus charges of three waters, from Hem (1985), Tables 17 and 18."""

from _a1_04 import ANALYTE, GREY, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# name, line below, metals, H+, minus without hydroxide, OH-, in mmol of charge per litre
WATERS = (("Salt River", "mean of a year", 10.22, 0, 10.18, 0), ("Lemonade Spring", "pH 1.9", 21.94, 12.6, 32.85, 0),
          ("Red Mountain", "pH 11.78", 4.20, 0, 0.93, 3.10))
assert round(WATERS[1][2] + WATERS[1][3], 2) == 34.54 and round(WATERS[2][4] + WATERS[2][5], 2) == 4.03


@figure("a1-04-three-waters", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Pairs of bars for three waters, plus and minus. Salt River: 10.22 and 10.18. Lemonade Spring: 21.94 from the metals and 12.6 from H+, striped, against "
            "32.85. Red Mountain: 4.20 against 0.93 and 3.10 from OH-, striped.")
def bars(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (0, 3), (0, 40), box=(1.2, 1.25, 13.1, 6.0))
    c.text((0.2, 6.5), STRUT + "charge, mmol/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(), yticks=(0, 10, 20, 30, 40), grid=True)

    def bar(x, low, high, ink, striped=False):
        (a, y0), (b, y1) = f(x - 0.13, low), f(x + 0.13, high)
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill="white" if striped else tint(ink, 0.55), color=ink, width=1.0)
        y = y0 + 0.14
        while striped and y < y1 - 0.02:
            c.segment((a, y), (b, y), color=ink, width=1.6)
            y += 0.14

    for k, (name, note, metal, acid, minus, base) in enumerate(WATERS):
        x = k + 0.5
        bar(x - 0.16, 0, metal, TITRANT)
        bar(x + 0.16, 0, minus, ANALYTE)
        if acid:
            bar(x - 0.16, metal, metal + acid, TITRANT, True)
            c.text((f(x - 0.31, 0)[0], f(0, metal + acid / 2)[1]), r"$\mathrm{H^+}$", pos="left", color=TITRANT)
        if base:
            bar(x + 0.16, minus, minus + base, ANALYTE, True)
            c.text((f(x + 0.31, 0)[0], f(0, minus + base / 2)[1]), r"$\mathrm{OH^-}$", pos="right", color=ANALYTE)
        for dx, v, ink in ((-0.16, metal + acid, TITRANT), (0.16, minus + base, ANALYTE)):
            c.text((f(x + dx, 0)[0], f(0, v)[1] + 0.25), f"{v:.2f}", color=ink)
            c.text((f(x + dx, 0)[0], 1.0), "plus" if dx < 0 else "minus", color=ink)
        c.text((f(x, 0)[0], 0.42), STRUT + f"{name}, {note}", color=GREY)
