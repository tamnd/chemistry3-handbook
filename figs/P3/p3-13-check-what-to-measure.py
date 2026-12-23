"""P3, Chapter 13, fig:sqz-check-what-to-measure. Four plans for new experiments."""

from _p3_13 import SKY, page, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-13-check-what-to-measure", size=(FULL, 2.2), kind="drawing",
        alt="Four cards. Plan 1: the share of ammonia at a pressure that is as low as possible. Plan 2: one temperature and "
            "ten pressures. Plan 3: one pressure and temperatures from 200 to 700 degrees Celsius. Plan 4: the point at 450 "
            "degrees and 100 atmospheres ten times more.")
def check_what_to_measure(c):
    page(c, FULL, 2.2)
    plans = (("Plan 1", ("one temperature,", "a pressure as low", "as possible")), ("Plan 2", ("one temperature,", "ten pressures")),
             ("Plan 3", ("one low pressure,", "from 200", "to 700 °C")), ("Plan 4", ("450 °C, 100 atm,", "ten times", "again")))
    for k, (head, text) in enumerate(plans):
        x = 0.35 + 3.25 * k
        c.rounded_rect(x, 0.6, x + 3.0, 5.0, 0.18, fill="#FBF7EC", color="#8A7B52", width=0.9)
        words(c, (x + 1.5, 4.35), head, size="large", color=SKY)
        c.segment((x + 0.3, 3.85), (x + 2.7, 3.85), color="#8A7B52", width=0.6)
        for j, t in enumerate(text):
            words(c, (x + 1.5, 3.2 - 0.62 * j), t)
