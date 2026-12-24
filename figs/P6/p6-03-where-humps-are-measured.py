"""P6, Chapter 3, fig:prt-where-humps. Four gaps and their humps on a logarithmic scale of temperature."""

from _p6_03 import FACTOR, FULL, MANY, graph, log, page, two_states, words
from _p6_numbers import KELVIN_CM

from chb.figlib import figure


@figure("p6-03-where-humps-are-measured", size=(FULL, 2.7), kind="graph",
        alt="Four humps of the same shape and height side by side. The scale of temperature goes from 0.1 to 10,000 "
            "K, with each mark ten times the one before. A gap of 1 per centimetre has its top at 0.6 K, 10 at 6 "
            "K, 100 at 60 K and 1000 at 600 K.")
def f(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.5, 1.35, 12.7, 5.2), (-1, 4), (0, 0.5), range(-1, 5), (0, 0.2, 0.4), "temperature / K", "",
              xticklabels=["0.1", "1", "10", "100", "1000", "10{,}000"])
    words(c, 1.15, 6.4, "heat capacity / $R$", pos="right")
    for i, gap in enumerate((1, 10, 100, 1000)):
        heat = lambda u: two_states(min(600.0, gap * KELVIN_CM / 10**u))[2]
        top = log(0.4168 * gap * KELVIN_CM) / log(10)
        assert abs(10**top / gap - 0.6) < 0.001
        f.curve(heat, max(-1, top - 1.1), min(4, top + 1.6), color=FACTOR if i % 2 else MANY, width=1.4, dash="solid" if i % 2 else "dashed")
        words(c, f(top, 0)[0], 5.35, f"{gap} cm$^{{-1}}$", color=FACTOR if i % 2 else MANY)
