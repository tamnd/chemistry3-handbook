"""S15, Chapter 6, fig:lou-summary-three-steps. From grams to grams in three steps, with the numbers of the cup."""

from _s15 import COUNTS, GREY, MARK, STRUT, box, link, page
from _s15_06 import M

from chb.figlib import FULL, figure

n = 5.0 / M["NaHCO3"]
assert f"{n:.4f}" == "0.0595" and f"{n * M['CO2']:.1f}" == "2.6"


@figure("s15-06-summary-three-steps", size=(FULL, 1.4), kind="map",
        alt="Four boxes in a row: grams of soda, moles of soda, moles of CO2, grams of CO2. Divided by M goes to the moles, times the ratio of the coefficients goes across, times M goes to the grams. "
            "The numbers under them are 5.0 g, 0.0595 mol, 0.0595 mol and 2.6 g.")
def f(c):
    page(c, FULL, 1.4)
    at = [box(c, 1.35 + 3.6 * k, 1.75, 2.1, 1.15, [w, s], MARK if k in (1, 2) else GREY, strong=k in (1, 2))
          for k, (w, s) in enumerate((("grams", "of soda"), ("moles", "of soda"), ("moles", r"of CO$_2$"), ("grams", r"of CO$_2$")))]
    for k, t in enumerate(("5.0 g", "0.0595 mol", "0.0595 mol", "2.6 g")):
        c.text((1.35 + 3.6 * k, 0.75), STRUT + t)
    for k, (t, colour) in enumerate(((r"$\div\,M$", MARK), (r"$\times$ ratio", COUNTS), (r"$\times\,M$", MARK))):
        link(c, at[k], at[k + 1], colour=colour)
        c.text((3.15 + 3.6 * k, 2.1), t, color=colour)
        c.text((3.15 + 3.6 * k, 2.85), ("step 1", "step 2", "step 3")[k], color="mutedtext")
