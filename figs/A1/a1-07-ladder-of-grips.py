"""A1, Chapter 7, fig:edt-grips. EDTA and calmagite on a ladder of powers of ten, for magnesium and for calcium, at pH 10."""

from _a1_07 import CA, CLAW, DYE, EDGE, GREY, INDICATOR, MG, STRUT, logk, page

from chb.figlib import FULL, figure

LOW, STEP = 3, 0.6
GAPS = {m: logk(m, 10) - DYE[m] for m in ("Mg", "Ca")}
assert f"{GAPS['Mg']:.2f}" == "2.66" and f"{GAPS['Ca']:.2f}" == "6.61"


@figure("a1-07-ladder-of-grips", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two ladders from 3 to 11 in powers of ten. For magnesium EDTA stands at 8.35 and calmagite at 5.69. For calcium EDTA stands at 10.25 and calmagite at 3.64.")
def grips(c):
    page(c, FULL, 2.8)

    def h(v):
        return 0.9 + STEP * (v - LOW)
    c.text((0.2, 6.75), STRUT + "$\\log_{10} K'$ at pH 10", pos="right", gap=0, color="mutedtext")
    for x, m, name, colour, words in ((4.3, "Mg", "magnesium", MG, "nearly three rungs"), (10.1, "Ca", "calcium", CA, "more than six rungs")):
        for s in (-0.55, 0.55):
            c.segment((x + s, h(LOW) - 0.25), (x + s, h(11) + 0.25), color=EDGE, width=2.4)
        for t in range(LOW, 12):
            c.segment((x - 0.55, h(t)), (x + 0.55, h(t)), color=EDGE, width=1.6)
            c.text((x - 0.8, h(t)), str(t), pos="left", gap=0, color="mutedtext")
        c.text((x, 0.25), STRUT + name, color=colour)
        for v, who, ink in ((logk(m, 10), "EDTA", CLAW), (DYE[m], "calmagite", INDICATOR)):
            y = h(v)
            c.segment((x - 0.68, y), (x + 0.68, y), color=ink, width=5.0)
            c.text((x + 0.95, y), STRUT + f"{who}, {v:.2f}", pos="right", gap=0, color=ink)
        a, b = h(DYE[m]) + 0.12, h(logk(m, 10)) - 0.12
        c.arrow((x + 0.0, a), (x + 0.0, b), color=GREY, width=1.2)
        c.text((x + 0.95, (a + b) / 2), STRUT + words, pos="right", gap=0, color="mutedtext")
