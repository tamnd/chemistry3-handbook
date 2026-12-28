"""A3, Chapter 14: problem honey."""

from _a3_14 import ANALYTE, WRONG, model, page, table
from chb.figlib import FULL, figure


@figure("a3-14-problem-honey", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A table with six instruments and two jars. Coloured light, infrared light, thin layer, liquid column and electrode "
            "report the same or nearly the same for both jars. The sixth, a special mass spectrometer for heavy carbon, reports a "
            "little less for the honey and a little more for the jar with syrup.")
def problem_honey(c):
    page(c, FULL, 2.5)
    table(c, 0.3, 6.1, (4.9, 3.9, 4.0), [
        ["", "honey", "honey with maize syrup"],
        ["coloured light", "yellow", "yellow, a little paler"],
        ["infrared light", "sugars and water", "sugars and water"],
        ["thin layer", "two spots", "the same two spots"],
        ["liquid column", "fructose, glucose", "fructose, glucose"],
        ["electrode, pH", "sour", "sour, a little less"],
        [["mass spectrometer", "that counts heavy carbon"], "a little less", "a little more"]], row=0.7,
        colours={(6, 1): ANALYTE, (6, 2): WRONG})
    model(c, 13.1, 0.4)
