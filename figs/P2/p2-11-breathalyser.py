"""P2, Chapter 11, fig:ele-breathalyser. Five tubes of the breath tester, and the dichromate that is left in each."""

from _p2_11_cell import ETHANOL_MG

from chb.figlib import BACK, FILL, WIDE, figure, tint

COLOURS = "real"         # metals, solutions and an indicator: no other colours in dark mode

YELLOW = "#E0A100"
AMOUNTS = (0.0, 0.04, 0.08, 0.12, 0.16)        # mg of ethanol


@figure("p2-11-breathalyser", size=(WIDE, 2.7), kind="graph",
        alt="Five sealed glass tubes with a liquid that goes from strong yellow at the left to nearly colourless at the right. Under "
            "them bars show the dichromate that is left: 100, 77, 55, 32 and 9 percent for 0, 0.04, 0.08, 0.12 and 0.16 "
            "milligrams of ethanol.")
def breath(c):
    left = [1 - a / ETHANOL_MG for a in AMOUNTS]
    assert [round(100 * f) for f in left] == [100, 77, 55, 32, 9]
    for k, (a, f) in enumerate(zip(AMOUNTS, left, strict=True)):
        x = 1.75 * k
        c.path([(x - 0.42, 3.1), (x + 0.42, 3.1), (x + 0.42, 4.1), (x - 0.42, 4.1)], closed=True, color=None,
               fill=tint(YELLOW, 1 - 0.92 * f), layer=BACK)
        c.segment((x - 0.42, 4.1), (x + 0.42, 4.1), color="muted", width=0.5)
        c.path([(x - 0.42, 3.1), (x + 0.42, 3.1), (x + 0.42, 4.9), (x + 0.12, 5.15), (x + 0.12, 5.6), (x - 0.12, 5.6),
                (x - 0.12, 5.15), (x - 0.42, 4.9)], closed=True, width=1.0)
        c.path([(x - 0.42, 0), (x + 0.42, 0), (x + 0.42, 2.0 * f), (x - 0.42, 2.0 * f)], closed=True, width=0.6,
               fill=tint(YELLOW, 0.45), layer=FILL)
        c.text((x, 2.0 * f + 0.27), f"{100 * f:.0f}\\,\\%")
        c.text((x, -0.32), f"{a:.2f}" if a else "0")
    c.segment((-0.8, 0), (7.8, 0), width=0.8)
    c.text((-0.85, 1.35), "dichromate", pos="left", gap=0)
    c.text((-0.85, 0.93), "that is left", pos="left", gap=0)
    c.text((-0.85, -0.32), "ethanol in mg", pos="left", gap=0)
