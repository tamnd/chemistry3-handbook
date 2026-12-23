"""A1, Chapter 7, fig:edt-way-back. A back titration as three bars of the same scale. One claw stands for 0.01 mmol, rounded."""

from _a1_07 import AL, CLAW, EDGE, STRUT, ZN, page, ring, tint

from chb.figlib import FULL, figure

IN, BACK = 25.00 * 0.0100, 9.35 * 0.0100
TAKEN = IN - BACK
assert (f"{IN:.4f}", f"{BACK:.4f}", f"{TAKEN:.4f}") == ("0.2500", "0.0935", "0.1565")


@figure("a1-07-way-back", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Three bars. All the EDTA that went in, 0.2500 mmol, as 25 open claws. The part that zinc finds again, 0.0935 mmol, as 9 claws with zinc. The difference, 0.1565 mmol, as 16 claws with aluminium that stay closed.")
def way_back(c):
    page(c, FULL, 2.7)
    x0, cm = 0.3, 51.0
    end = x0 + cm * IN
    cut = x0 + cm * TAKEN
    for y, a, b, n, holds, colour, words in ((5.35, x0, end, 25, None, CLAW, "went in: 0.2500 mmol of EDTA, all claws free"),
                                             (3.35, cut, end, 9, "Zn", ZN, "zinc finds: 0.0935 mmol"),
                                             (1.35, x0, cut, 16, "Al", AL, "the difference: 0.1565 mmol of aluminium")):
        c.polygon([(a, y - 0.42), (b, y - 0.42), (b, y + 0.42), (a, y + 0.42)], fill=tint(colour, 0.92), color=colour, width=1.1)
        for i in range(n):
            ring(c, a + (b - a) * (i + 0.5) / n, y, 0.19, holds=holds)
        c.text((a + 0.05 if a == x0 else b - 0.05, y + 0.78), STRUT + words, pos="right" if a == x0 else "left", gap=0, color=colour)
    for x in (cut, end, x0):
        c.segment((x, 1.8 if x == cut else 0.93), (x, 4.9), color=EDGE, width=0.8, dash="dashed")
    c.text(((x0 + cut) / 2, 3.35), STRUT + "closed before, and they stay closed", color=AL)
    c.text((6.73, 0.45), STRUT + "one claw for 0.01 mmol, rounded", color="mutedtext")
