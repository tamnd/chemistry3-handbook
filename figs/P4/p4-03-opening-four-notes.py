"""P4, Chapter 3, fig:hon-opening. The sheet with run 26 and the four notes that came back."""

from _p4_03 import (BACK, FORMED, FORWARD, FULL, GONE26, HIDDEN, K1, K2, K3, K4, T26, U1, U2, U3, U4, USED, card, dots, frame, lines, page,
                    tint)

from chb.figlib import figure

NOTES = ((K1, U1, "line of logarithms", USED), (K2, U2, "the curve", FORWARD), (K3, U3, "the curve, end free", HIDDEN),
         (K4, U4, "line, raw pressure", BACK))


@figure("p4-03-opening-four-notes", size=(FULL, 2.05), kind="story",
        alt="Left, a sheet with run 26: sixteen dots that rise and level off. An arrow leads to four small notes. Note 1, line of "
            "logarithms: 0.0900 plus or minus 0.0003 per minute. Note 2, the curve: 0.0914 plus or minus 0.0002. Note 3, the curve with a free "
            "end: 0.0923 plus or minus 0.0003. Note 4, line through the raw pressure: 0.0973 plus or minus 0.0007.")
def notes(c):
    page(c, FULL, 2.05)
    card(c, 0.05, 0.1, 4.55, 5.1, color=FORMED, fill="white")
    lines(c, 0.3, 4.75, "run 26, 55 °C", "16 readings", step=0.45)
    f = frame(c, (0, 40), (0, 340), (0.85, 0.75, 4.1, 3.55))
    f.axes("", "", xticks=(0, 40), yticks=(0, 300), grid=False, over=0.15)
    dots(c, f, T26, GONE26, color=USED, r=1.5)
    c.arrow((4.7, 2.6), (5.3, 2.6), width=1.3, color=FORMED)
    for i, (k, u, how, colour) in enumerate(NOTES):
        x, y = 5.45 + 4.05 * (i % 2), 2.7 - 2.6 * (i // 2)
        card(c, x, y, x + 3.85, y + 2.4, color=colour, fill=tint(colour, 0.9), width=1.0)
        c.text((x + 0.2, y + 2.05), f"{i + 1}  {how}", pos="right", gap=0, color=colour)
        c.label((x + 1.92, y + 1.2), f"k = {k:.4f}", pos="center")
        c.label((x + 1.92, y + 0.55), f"\\pm\\,{u:.4f}\\ \\mathrm{{per\\ min}}", pos="center")
