"""A3, Chapter 10: problem flight page."""

from _a3_10 import flight_page, page, words
from chb.figlib import FULL, figure


@figure("a3-10-problem-flight-page", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="A record of signal against time from 6.5 to 11 microseconds with three hills. Two are known: 110.0712 at 7.460 and "
            "195.0877 at 9.912 microseconds. The third at 10.111 microseconds has a question mark.")
def problem_flight_page(c):
    page(c, FULL, 2.7)
    flight_page(c, 4.6)
    words(c, 0.2, 0.3, "model", "mutedtext", "right")
