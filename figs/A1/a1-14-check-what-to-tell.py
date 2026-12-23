"""A1, Chapter 14, fig:qua-check-reports. Four reports about one well, for the check. They are invented."""

from _a1_14 import letter, page, words

from chb.figlib import FULL, figure

REPORTS = (("Report A", ("Nitrate in the well:", "not found.")), ("Report B", ("Nitrate:", "38.2417 mg/L.")), ("Report C", ("The water of 4 May has 38 mg", "nitrate per litre, between", "34 and 42. This is below 50.")),
           ("Report D", ("We tested the water.", "It is fine.")))


@figure("a1-14-check-what-to-tell", size=(FULL, 2.0), aspect="auto", kind="diagram",
        alt="Four sheets. A: nitrate in the well, not found. B: nitrate, 38.2417 milligram in a litre. C: the water of 4 May has 38 milligram nitrate per litre, between 34 and 42, this is below 50. D: we tested the water, it is "
            "fine.")
def reports(c):
    page(c, FULL, 2.0)
    for k, (head, rows) in enumerate(REPORTS):
        letter(c, 0.4 + 6.6 * (k % 2), 2.7 - 2.5 * (k // 2), 6.0, 2.25, rows, head=head, step=0.48)
