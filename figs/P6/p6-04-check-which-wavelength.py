"""P6, Chapter 4, fig:mon-check-wavelength. Four thermal wavelengths without the names of the gases."""

from _p6_04 import FULL, SMALL, WAY, page, rect, wave, words

from chb.figlib import figure


@figure("p6-04-check-which-wavelength", size=(FULL, 2.0), kind="graph",
        alt="Four bars: (a) 45 picometres, (b) 11 picometres, (c) 71 picometres and (d) 50.5 picometres.")
def f(c):
    page(c, FULL, 2.0)
    rows = (("a", wave("He", 373.15), "45"), ("b", wave("Kr"), "11"), ("c", wave("H2"), "71"), ("d", wave("He"), "50.5"))
    for i, (s, v, shown) in enumerate(rows):
        assert abs(v - float(shown)) < 0.5, (s, v)
        y = 4.2 - 1.0 * i
        words(c, 1.9, y, f"({s})")
        rect(c, 2.4, y - 0.27, 2.4 + 0.11 * v, y + 0.27, color=WAY, fill=WAY, k=0.6, width=0.8)
        words(c, 2.6 + 0.11 * v, y, f"{shown} pm", pos="right")
    c.segment((2.4, 0.7), (2.4, 4.7), width=0.8)
    words(c, 6.7, 0.3, "Two of the bars belong to one gas.", size=SMALL)
