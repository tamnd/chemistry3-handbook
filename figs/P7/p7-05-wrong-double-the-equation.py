"""P7, Chapter 5, fig:nst-wrong-double-the-equation. Doubling an equation, wrong and right."""

from _p7 import STRUT, ion, page
from _p7_05 import TEN, say

from chb.figlib import FULL, MARK, figure

assert round(TEN) == 59 and round(TEN / 2) == 30


@figure("p7-05-wrong-double-the-equation", size=(FULL, 3.2), kind="drawing",
        alt="Two boxes with the equation of two silver ions and two electrons. Left, crossed out: the factor is halved and the activity is not squared. Right: the factor is halved and the "
            "activity is squared, which gives the same law as before. Below: a silver ion with one charge gives 59 millivolts for a factor of ten, a copper ion with two charges 30.")
def double(c):
    page(c, FULL, 3.2)
    for x, title, line, last in ((0.2, "wrong", r"E = E^\circ + \frac{RT}{2F}\,\ln a", "30 mV for a factor of ten"),
                                 (6.95, "right", r"E = E^\circ + \frac{RT}{2F}\,\ln a^2 = E^\circ + \frac{RT}{F}\,\ln a", "59 mV, as before")):
        bad = title == "wrong"
        c.rounded_rect(x, 3.35, x + 6.3, 7.9, 0.15, color="#B3261E" if bad else "accent", width=1.3, fill="white")
        c.text((x + 3.15, 7.45), STRUT + title, color="#B3261E" if bad else "accent")
        c.label((x + 3.15, 6.6), r"\mathrm{2\,Ag^+ + 2\,e^- \to 2\,Ag}", pos="center")
        c.label((x + 3.15, 5.3), line, pos="center")
        c.text((x + 3.15, 4.0), STRUT + last)
    c.segment((1.3, 4.65), (5.4, 5.95), width=1.6, color="#B3261E", layer=MARK)
    c.text((6.73, 2.6), STRUT + "For a metal and its ion, the charge of one ion decides:")
    ion(c, 2.0, 1.3, 1, r=0.3)
    say(c, (2.4, 1.3), "one charge: 59 mV", gap=2)
    c.circle((8.0, 1.3), 0.4, color="#BE123C", width=0.8, fill="#BE123C", layer=MARK)
    for d in (-0.18, 0.18):
        c.segment((8.0 + d - 0.12, 1.3), (8.0 + d + 0.12, 1.3), color="white", width=1.0, layer=MARK)
        c.segment((8.0 + d, 1.18), (8.0 + d, 1.42), color="white", width=1.0, layer=MARK)
    say(c, (8.5, 1.3), "two charges: 30 mV", gap=2)
    c.text((2.0, 0.6), STRUT + "silver ion")
    c.text((8.0, 0.6), STRUT + "copper ion")
