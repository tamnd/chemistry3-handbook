"""S15, Chapter 11, fig:bur-road-of-the-sum. From two volumes to a concentration: down, across, up."""

from _s15 import COUNTS, GREY, TWO, page
from _s15_11 import MARK, card, words

from chb.figlib import FULL, figure, tint


@figure("s15-11-road-of-the-sum", size=(FULL, 2.6), kind="drawing",
        alt="Four places. Upper left: volume from the burette, in litres. An arrow goes down, times the known concentration, to moles of the known substance. A bridge goes across, by the coefficients of the equation, to moles of the unknown substance. An arrow goes up, divided by the volume in the flask, to the concentration of the unknown substance.")
def f(c):
    page(c, FULL, 2.6)
    left, right, up, low, w, h = 2.45, 11.0, 5.65, 1.0, 4.4, 1.25
    card(c, left, up, w, h, ["volume from the", "burette, in L"], TWO)
    card(c, right, up, w, h, ["unknown solution:", "moles in each litre"], COUNTS)
    c.path([(left + w / 2, low - 0.35), (right - w / 2, low - 0.35), (right - w / 2, low + 0.35), (left + w / 2, low + 0.35)], closed=True, color="muted", width=0.6, fill=tint(GREY, 0.82))
    card(c, left, low, w, h, ["known substance:", "moles"], TWO)
    card(c, right, low, w, h, ["unknown substance:", "moles"], COUNTS)
    c.arrow((left, up - h / 2 - 0.08), (left, low + h / 2 + 0.08), color=MARK, width=2.0)
    c.arrow((left + w / 2 + 0.1, low), (right - w / 2 - 0.1, low), color=MARK, width=2.0)
    c.arrow((right, low + h / 2 + 0.08), (right, up - h / 2 - 0.08), color=MARK, width=2.0)
    words(c, left + 0.2, 3.55, [r"1. times the known", "concentration"], pos="right", gap=1, color=MARK)
    words(c, right - 0.2, 3.55, ["3. divided by the", "volume in the flask"], pos="left", gap=1, color=MARK)
    words(c, 6.73, 1.95, ["2. across, by the", "coefficients"], color=MARK)
