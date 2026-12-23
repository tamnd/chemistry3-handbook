"""E1, Chapter 1, fig:soa-lab-hardness-page. An invented page of a water report with the three lines that the lab needs."""

from _e1 import page
from _e1_label import report

from chb.figlib import figure

CALCIUM, MAGNESIUM = 96, 7.0                 # mg/L, invented
HARDNESS = CALCIUM * 100.09 / 40.08 + MAGNESIUM * 100.09 / 24.305
assert round(HARDNESS, -1) == 270


@figure("e1-01-lab-hardness-page", size=(4.77, 1.6), kind="drawing",
        alt="A page with the title water report, an example. Its lines are pH 7.6, calcium 96, magnesium 7.0, sodium 18, chloride 31, and hardness 270 as "
            "calcium carbonate, all but the pH in milligrams in a litre. The lines for calcium, magnesium and hardness are marked.")
def hardness_page(c):
    page(c, 4.77, 1.6)
    rows = [("pH", "7.6"), ("calcium", f"{CALCIUM} mg/L"), ("magnesium", f"{MAGNESIUM} mg/L"), ("sodium", "18 mg/L"), ("chloride", "31 mg/L"),
            ("hardness, as calcium carbonate", f"{round(HARDNESS, -1):.0f} mg/L")]
    y = report(c, 0.9, 3.92, 10.3, "Water report (an example)", rows, marks=(1, 2, 5), value=0.66)
    assert y > 0.1
