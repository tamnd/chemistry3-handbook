"""B2, Chapter 10, fig:rsp-ladder. The chain on the ladder of potentials, with the protons that each fall lifts."""

from _b2_10 import AIR, CYT, ELECTRON, NAD, PROTON, Q, SMALL, Scale, machine, oxygen, page, proton, say, two, volts, volts_axis, water
from chb.figlib import FULL, figure

H = 3.4


@figure("b2-10-ladder-with-pumps", size=(FULL, H), kind="graph",
        alt="An upright scale of volts, minus 0.4 at the top. Four rungs go down to the right: NADH at minus 0.32, Q at plus 0.07, cytochrome c at "
            "plus 0.25 and oxygen at plus 0.82. On each fall stands a machine: Complex I with four orange plus signs, Complex III with four and "
            "Complex IV with two.")
def draw(c):
    page(c, FULL, H)
    s = Scale(0.75, 7.45, -0.4, 0.9)
    volts_axis(c, s, 1.25, (-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8))
    rungs = ((1.7, 3.8, NAD, "NADH"), (4.75, 6.65, Q, "Q"), (7.55, 9.75, CYT, r"cytochrome \textit{c}"), (10.75, 13.1, AIR, "oxygen, water"))
    for x0, x1, e, words in rungs:
        c.segment((x0, s(e)), (x1, s(e)), color=ELECTRON, width=2.6)
        say(c, (x0 + x1) / 2, s(e) - 0.3, words)
        say(c, (x0 + x1) / 2, s(e) + 0.28, volts(e), color=ELECTRON, size=SMALL)
    for (a, b), n in zip(zip(rungs, rungs[1:], strict=False), ("I", "III", "IV"), strict=True):
        x = (a[1] + b[0]) / 2
        top, low = s(a[2]), s(b[2])
        machine(c, x - 0.36, low + 0.02, x + 0.36, top - 0.02, light=0.75)
        c.arrow((x, top - 0.12), (x, low + 0.12), color=ELECTRON, width=2.0)
        y = top + {"I": 0.0, "III": 0.6, "IV": 0.0}[n]
        say(c, x + 0.52, y, "Complex " + n, "right")
        k = {"I": 4, "III": 4, "IV": 2}[n]
        for j in range(k):
            proton(c, x + 0.7 + 0.37 * (j % 2), y - 0.44 - 0.38 * (j // 2), 0.15)
    say(c, 1.6, 0.95, "the plus signs: the protons that are lifted for two electrons", "right", PROTON, SMALL)
